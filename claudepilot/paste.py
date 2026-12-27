"""Écrit un texte d'un seul coup là où est le curseur, par Ctrl+V, puis rend son contenu au presse-papiers.

Envoyé touche par touche, un texte s'affiche au rythme de l'appli : dans un éditeur web (Claude, Slack, Notion…),
chaque lettre relance tout l'éditeur et la phrase défile lentement. Collée, elle apparaît en entier, quelle que soit
sa longueur. Tout se passe dans le fil de l'interface.
"""
from __future__ import annotations

import ctypes
import logging
import time
from ctypes import wintypes

from . import winapi

log = logging.getLogger(__name__)

user32, kernel32 = winapi.user32, winapi.kernel32
user32.OpenClipboard.argtypes = [wintypes.HWND]
user32.OpenClipboard.restype = wintypes.BOOL
user32.CloseClipboard.restype = wintypes.BOOL
user32.EmptyClipboard.restype = wintypes.BOOL
user32.EnumClipboardFormats.argtypes = [wintypes.UINT]
user32.EnumClipboardFormats.restype = wintypes.UINT
user32.GetClipboardData.argtypes = [wintypes.UINT]
user32.GetClipboardData.restype = wintypes.HANDLE
user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
user32.SetClipboardData.restype = wintypes.HANDLE
user32.GetClipboardSequenceNumber.restype = wintypes.DWORD
user32.RegisterClipboardFormatW.argtypes = [wintypes.LPCWSTR]
user32.RegisterClipboardFormatW.restype = wintypes.UINT
kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
kernel32.GlobalAlloc.restype = wintypes.HGLOBAL
kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalLock.restype = ctypes.c_void_p
kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalSize.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalSize.restype = ctypes.c_size_t
kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalFree.restype = wintypes.HGLOBAL

CF_UNICODETEXT, GMEM_MOVEABLE = 13, 0x2
VK_CONTROL, VK_V = 0x11, 0x56
# Formats qui ne sont pas de simples blocs de mémoire (images GDI, objets OLE). Windows recrée l'image à partir du
# format DIB, qui est gardé.
_GDI_FORMATS = {2, 3, 9, 14, 0x80, 0x82, 0x83, 0x8E}
_OLE_FORMATS = ("DataObject", "Ole Private Data")
# Le texte dicté ne fait que passer : ni dans l'historique (Win+V), ni envoyé aux autres appareils.
_NO_HISTORY = ("CanIncludeInClipboardHistory", "CanUploadToCloudClipboard")
_NO_MONITOR = "ExcludeClipboardContentFromMonitorProcessing"


def _format(name: str) -> int:
    return user32.RegisterClipboardFormatW(name)


def _set(fmt: int, data: bytes) -> bool:
    handle = kernel32.GlobalAlloc(GMEM_MOVEABLE, max(1, len(data)))
    if not handle:
        return False
    ctypes.memmove(kernel32.GlobalLock(handle), data, len(data))
    kernel32.GlobalUnlock(handle)
    if not user32.SetClipboardData(fmt, handle):  # accepté, le bloc appartient à Windows
        kernel32.GlobalFree(handle)
        return False
    return True


class Paster:
    def __init__(self, hwnd: int):
        self.hwnd = hwnd  # propriétaire du presse-papiers pendant le collage
        self._saved: list[tuple[int, bytes]] | None = None
        self._sequence = 0  # état du presse-papiers après notre dernier texte

    def write(self, text: str) -> bool:
        """False : Windows a refusé le clavier (appli lancée en administrateur, par exemple)."""
        if not text:
            return True
        if winapi.needs_keystrokes() or not self._put(text.removeprefix(" ")):
            return winapi.type_text(text)
        # L'espace entre deux phrases est tapé : certains éditeurs l'enlèvent au début d'un texte collé.
        keys = winapi.key_events(" ") if text.startswith(" ") else []
        up = winapi.KEYEVENTF_KEYUP
        keys += [(VK_CONTROL, 0, 0), (VK_V, 0, 0), (VK_V, 0, up), (VK_CONTROL, 0, up)]
        if winapi.send_keys(keys):
            return True
        self.restore()
        return False

    def restore(self) -> None:
        """Remet ce qui était copié avant la dictée, sauf si l'utilisateur a copié autre chose depuis."""
        saved = self._saved
        if saved is None:
            return
        if user32.GetClipboardSequenceNumber() == self._sequence:
            if not self._open():
                return  # gardé : le prochain appel réessaie
            try:
                user32.EmptyClipboard()
                for fmt, data in saved:
                    _set(fmt, data)
                if saved:
                    present = {fmt for fmt, _data in saved}
                    for fmt in map(_format, _NO_HISTORY):  # il y est déjà : pas de doublon dans l'historique
                        if fmt not in present:
                            _set(fmt, bytes(4))
            finally:
                user32.CloseClipboard()
        self._saved = None

    @property
    def to_restore(self) -> bool:
        return self._saved is not None

    def _open(self) -> bool:
        for _ in range(10):  # une autre appli peut l'avoir ouvert un court instant
            if user32.OpenClipboard(self.hwnd):
                return True
            time.sleep(0.01)
        log.warning("Presse-papiers occupé par une autre appli")
        return False

    def _put(self, text: str) -> bool:
        if not self._open():
            return False
        try:
            if self._saved is None or user32.GetClipboardSequenceNumber() != self._sequence:
                self._saved = self._read()
            user32.EmptyClipboard()
            ok = _set(CF_UNICODETEXT, (text.replace("\n", "\r\n") + "\0").encode("utf-16-le"))
            for name in (*_NO_HISTORY, _NO_MONITOR):
                _set(_format(name), bytes(4))
        finally:
            user32.CloseClipboard()
        self._sequence = user32.GetClipboardSequenceNumber()
        return ok

    @staticmethod
    def _read() -> list[tuple[int, bytes]]:
        skipped = _GDI_FORMATS | {_format(name) for name in _OLE_FORMATS}
        result, fmt = [], 0
        while fmt := user32.EnumClipboardFormats(fmt):
            if fmt in skipped or 0x200 <= fmt <= 0x3FF:  # formats privés ou GDI d'une appli
                continue
            handle = user32.GetClipboardData(fmt)
            pointer = kernel32.GlobalLock(handle) if handle else None
            if pointer:
                result.append((fmt, ctypes.string_at(pointer, kernel32.GlobalSize(handle))))
                kernel32.GlobalUnlock(handle)
        return result
