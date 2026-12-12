# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_css_catalog_393ae2ccfc3771bdb23defe0_4ef3e4febe = False
def fn_t2p_css_catalog_393ae2ccfc3771bdb23defe0_4ef3e4febe(state):
    "Generated function: fn_t2p_css_catalog_393ae2ccfc3771bdb23defe0_4ef3e4febe"
    global _linked_fn_t2p_css_catalog_393ae2ccfc3771bdb23defe0_4ef3e4febe, unit_0e067794d24b, unit_309098c0b4bf, unit_6d13786929fb, unit_9b5d52900573, unit_fe6885b137bf
    if not _linked_fn_t2p_css_catalog_393ae2ccfc3771bdb23defe0_4ef3e4febe:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from harness._translated.units.apps.desktop.lib.welcome import welcome_d666936cca as unit_309098c0b4bf
        from harness._translated.units.apps.desktop.renderer import welcome_73118db72f as unit_6d13786929fb
        from harness._translated.units.apps.desktop.renderer.assets import window_material_14dee2d426 as unit_9b5d52900573
        from harness._translated.units.apps.desktop.lib.welcome import brand_font_ebfcd7b791 as unit_fe6885b137bf
        _linked_fn_t2p_css_catalog_393ae2ccfc3771bdb23defe0_4ef3e4febe = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_fe6885b137bf.fn_t2p_css_data_cca9d6683df3d76fde64f8e5b15_c08456ef3c(state)
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_309098c0b4bf.fn_t2p_css_data_76ca1bbc1c77f0d4016b091a5b5_d41daf5611(state)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_9b5d52900573.fn_t2p_css_data_eff98bb30a19c09fcdf4ab45a34_2145876b1b(state)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_6d13786929fb.fn_t2p_css_data_6284539789d8523083d53ce8d70_29dcebf531(state)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _roots.keep(_Vector([value_2, value_4, value_6, value_8], 4))
                local_t2p_l22361_e746927d68_9 = _roots.bind(_Cell(value_9))
            try:
                value_11 = _Cell("/sources/deepseek-harness/apps/desktop/lib/welcome/brand-font.css")
                value_12 = _Cell("/sources/deepseek-harness/apps/desktop/lib/welcome/welcome.css")
                value_13 = _Cell("/sources/deepseek-harness/apps/desktop/renderer/welcome.css")
                value_14 = _Vector([value_11, value_12, value_13], 3)
                local_t2p_l22362_5aabc28d29_14 = _roots.bind(_Cell(value_14))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_16 = _roots.keep(local_t2p_l22361_e746927d68_9)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _roots.keep(local_t2p_l22362_5aabc28d29_14)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssCatalog_1025____b272e0f104(state, value_17, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value
