# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_call_31082___93be6e9bc4 = False
def fn_chunk_react_virtual_mjs_t2p_call_31082___93be6e9bc4(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_31082___93be6e9bc4"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
        local_t2p_l181_d33c509333_2 = local_t2p_l181_d33c509333_2._value if not local_t2p_l181_d33c509333_2._state else local_t2p_l181_d33c509333_2.get()
        local_t2p_l183_c8ce4b4dfb_4 = local_t2p_l183_c8ce4b4dfb_4._value if not local_t2p_l183_c8ce4b4dfb_4._state else local_t2p_l183_c8ce4b4dfb_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_31082___93be6e9bc4, unit_51fda80c043a, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_31082___93be6e9bc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_31082___93be6e9bc4 = True
    try:
        value_6 = local_t2p_l179_3f91bb9e57_0
        value_7 = local_t2p_l183_c8ce4b4dfb_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l180_1b5db7117d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l181_d33c509333_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l183_c8ce4b4dfb_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_31082____ad329f0f54(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_34862___0e95f503b6 = False
def fn_chunk_react_virtual_mjs_t2p_call_34862___0e95f503b6(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2, local_t2p_l438_aa2616c465_3, local_t2p_l439_3c123da189_4, local_t2p_l440_8d797c0d3a_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_34862___0e95f503b6"
    if not _by_value:
        local_t2p_l435_db9aa165d2_0 = local_t2p_l435_db9aa165d2_0._value if not local_t2p_l435_db9aa165d2_0._state else local_t2p_l435_db9aa165d2_0.get()
        local_t2p_l436_f9299e6a57_1 = local_t2p_l436_f9299e6a57_1._value if not local_t2p_l436_f9299e6a57_1._state else local_t2p_l436_f9299e6a57_1.get()
        local_t2p_l437_889804e607_2 = local_t2p_l437_889804e607_2._value if not local_t2p_l437_889804e607_2._state else local_t2p_l437_889804e607_2.get()
        local_t2p_l438_aa2616c465_3 = local_t2p_l438_aa2616c465_3._value if not local_t2p_l438_aa2616c465_3._state else local_t2p_l438_aa2616c465_3.get()
        local_t2p_l440_8d797c0d3a_5 = local_t2p_l440_8d797c0d3a_5._value if not local_t2p_l440_8d797c0d3a_5._state else local_t2p_l440_8d797c0d3a_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_34862___0e95f503b6, unit_010ddc700f9b, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_34862___0e95f503b6:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_34862___0e95f503b6 = True
    try:
        value_7 = local_t2p_l435_db9aa165d2_0
        value_8 = local_t2p_l436_f9299e6a57_1
        value_9 = local_t2p_l440_8d797c0d3a_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l437_889804e607_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l438_aa2616c465_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l440_8d797c0d3a_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_34862____0a6cf72b87(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8 = False
def fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8(state, local_t2p_l469_aa49a37ac2_0, local_t2p_l470_0dc2b312c2_1, local_t2p_l471_c83676c4ec_2, local_t2p_l472_0e053d156a_3, local_t2p_l473_c953517ffb_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8"
    if not _by_value:
        local_t2p_l469_aa49a37ac2_0 = local_t2p_l469_aa49a37ac2_0._value if not local_t2p_l469_aa49a37ac2_0._state else local_t2p_l469_aa49a37ac2_0.get()
        local_t2p_l470_0dc2b312c2_1 = local_t2p_l470_0dc2b312c2_1._value if not local_t2p_l470_0dc2b312c2_1._state else local_t2p_l470_0dc2b312c2_1.get()
        local_t2p_l471_c83676c4ec_2 = local_t2p_l471_c83676c4ec_2._value if not local_t2p_l471_c83676c4ec_2._state else local_t2p_l471_c83676c4ec_2.get()
        local_t2p_l473_c953517ffb_4 = local_t2p_l473_c953517ffb_4._value if not local_t2p_l473_c953517ffb_4._state else local_t2p_l473_c953517ffb_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_35162___c2fe29fba8 = True
    try:
        value_6 = local_t2p_l469_aa49a37ac2_0
        value_7 = local_t2p_l473_c953517ffb_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l470_0dc2b312c2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l471_c83676c4ec_2
        value_12 = _Cell(value_11)
        value_13 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_35162____8f81011539(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194 = False
def fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194(state, local_t2p_l484_6f79ce13b2_0, local_t2p_l485_5c45851d91_1, local_t2p_l486_cac44bebe9_2, local_t2p_l487_b0a398fc1c_3, local_t2p_l488_78b76163f2_4, local_t2p_l489_42336b02b8_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194"
    if not _by_value:
        local_t2p_l484_6f79ce13b2_0 = local_t2p_l484_6f79ce13b2_0._value if not local_t2p_l484_6f79ce13b2_0._state else local_t2p_l484_6f79ce13b2_0.get()
        local_t2p_l485_5c45851d91_1 = local_t2p_l485_5c45851d91_1._value if not local_t2p_l485_5c45851d91_1._state else local_t2p_l485_5c45851d91_1.get()
        local_t2p_l486_cac44bebe9_2 = local_t2p_l486_cac44bebe9_2._value if not local_t2p_l486_cac44bebe9_2._state else local_t2p_l486_cac44bebe9_2.get()
        local_t2p_l487_b0a398fc1c_3 = local_t2p_l487_b0a398fc1c_3._value if not local_t2p_l487_b0a398fc1c_3._state else local_t2p_l487_b0a398fc1c_3.get()
        local_t2p_l489_42336b02b8_5 = local_t2p_l489_42336b02b8_5._value if not local_t2p_l489_42336b02b8_5._state else local_t2p_l489_42336b02b8_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194, unit_408a44ecdc23
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        _linked_fn_chunk_react_virtual_mjs_t2p_call_35226___20a6b30194 = True
    try:
        value_7 = local_t2p_l484_6f79ce13b2_0
        value_8 = local_t2p_l485_5c45851d91_1
        value_9 = local_t2p_l489_42336b02b8_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l486_cac44bebe9_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l487_b0a398fc1c_3
        value_14 = _Cell(value_13)
        value_15 = unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_fn_35226____264e23a243(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345 = False
def fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345(state, local_t2p_l843_fa5e63dcb0_0, local_t2p_l844_629c53ca5e_1, local_t2p_l845_203952d32f_2, local_t2p_l846_4f06959680_3, local_t2p_l847_6e7a22aa7c_4, local_t2p_l848_a567c30fd7_5, local_t2p_l849_f06c4e3c00_6, local_t2p_l850_0b696ecda2_7, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345"
    if not _by_value:
        local_t2p_l843_fa5e63dcb0_0 = local_t2p_l843_fa5e63dcb0_0._value if not local_t2p_l843_fa5e63dcb0_0._state else local_t2p_l843_fa5e63dcb0_0.get()
        local_t2p_l844_629c53ca5e_1 = local_t2p_l844_629c53ca5e_1._value if not local_t2p_l844_629c53ca5e_1._state else local_t2p_l844_629c53ca5e_1.get()
        local_t2p_l845_203952d32f_2 = local_t2p_l845_203952d32f_2._value if not local_t2p_l845_203952d32f_2._state else local_t2p_l845_203952d32f_2.get()
        local_t2p_l846_4f06959680_3 = local_t2p_l846_4f06959680_3._value if not local_t2p_l846_4f06959680_3._state else local_t2p_l846_4f06959680_3.get()
        local_t2p_l847_6e7a22aa7c_4 = local_t2p_l847_6e7a22aa7c_4._value if not local_t2p_l847_6e7a22aa7c_4._state else local_t2p_l847_6e7a22aa7c_4.get()
        local_t2p_l848_a567c30fd7_5 = local_t2p_l848_a567c30fd7_5._value if not local_t2p_l848_a567c30fd7_5._state else local_t2p_l848_a567c30fd7_5.get()
        local_t2p_l850_0b696ecda2_7 = local_t2p_l850_0b696ecda2_7._value if not local_t2p_l850_0b696ecda2_7._state else local_t2p_l850_0b696ecda2_7.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345, unit_51fda80c043a, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2981____85dda98345 = True
    try:
        value_9 = local_t2p_l843_fa5e63dcb0_0
        value_10 = local_t2p_l844_629c53ca5e_1
        value_11 = local_t2p_l845_203952d32f_2
        value_12 = local_t2p_l846_4f06959680_3
        value_13 = local_t2p_l850_0b696ecda2_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l847_6e7a22aa7c_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l848_a567c30fd7_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l850_0b696ecda2_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_4232____2a75566bc3 = False
def fn_chunk_react_virtual_mjs_t2p_fn_4232____2a75566bc3(state, local_t2p_l947_dfaeb78d22_0, local_t2p_l948_6a49b6293e_1, local_t2p_l949_8b2ab5495f_2, local_t2p_l950_7de07bd2bf_3, local_t2p_l951_11288e5c97_4, local_t2p_l952_472874aa9d_5, local_t2p_l953_200146000a_6, local_t2p_l954_f29885f9c6_7, local_t2p_l955_ed4038ec66_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_4232____2a75566bc3"
    if not _by_value:
        local_t2p_l947_dfaeb78d22_0 = local_t2p_l947_dfaeb78d22_0._value if not local_t2p_l947_dfaeb78d22_0._state else local_t2p_l947_dfaeb78d22_0.get()
        local_t2p_l948_6a49b6293e_1 = local_t2p_l948_6a49b6293e_1._value if not local_t2p_l948_6a49b6293e_1._state else local_t2p_l948_6a49b6293e_1.get()
        local_t2p_l949_8b2ab5495f_2 = local_t2p_l949_8b2ab5495f_2._value if not local_t2p_l949_8b2ab5495f_2._state else local_t2p_l949_8b2ab5495f_2.get()
        local_t2p_l950_7de07bd2bf_3 = local_t2p_l950_7de07bd2bf_3._value if not local_t2p_l950_7de07bd2bf_3._state else local_t2p_l950_7de07bd2bf_3.get()
        local_t2p_l951_11288e5c97_4 = local_t2p_l951_11288e5c97_4._value if not local_t2p_l951_11288e5c97_4._state else local_t2p_l951_11288e5c97_4.get()
        local_t2p_l952_472874aa9d_5 = local_t2p_l952_472874aa9d_5._value if not local_t2p_l952_472874aa9d_5._state else local_t2p_l952_472874aa9d_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_4232____2a75566bc3, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_4232____2a75566bc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_4232____2a75566bc3 = True
    try:
        value_10 = local_t2p_l948_6a49b6293e_1
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = local_t2p_l949_8b2ab5495f_2
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l956_b36f784e82_15 = _Cell(value_15)
        value_17 = local_t2p_l956_b36f784e82_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_18, "readOffset", True, True)
        local_t2p_l957_c869e195b8_19 = value_19
        value_21 = local_t2p_l950_7de07bd2bf_3
        value_22 = local_t2p_l957_c869e195b8_19
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_21, value_22, True)
        value_24 = local_t2p_l957_c869e195b8_19
        value_25 = value_24
        value_26 = value_25
        value_27 = local_t2p_l951_11288e5c97_4
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        local_t2p_l958_98f1915cd5_28 = value_28
        value_30 = local_t2p_l958_98f1915cd5_28
        value_31 = value_30.tag
        value_32 = value_31 == 0
        value_33 = value_32
        if not value_32:
            value_34 = local_t2p_l958_98f1915cd5_28
            value_35 = value_34.tag
            value_36 = value_35 == 1
            value_33 = value_36
        if value_33:
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_37 = value_38
        else:
            value_39 = local_t2p_l958_98f1915cd5_28
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_41 = _Vector([], 0)
            local_t2p_l959_2bb5b029e5_41 = _Cell(value_41)
            value_43 = local_t2p_l959_2bb5b029e5_41
            value_44 = value_43
            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_44, "fallback", True, True)
            value_37 = value_45
        value_46 = value_37
        value_47 = local_t2p_l947_dfaeb78d22_0
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_49 = local_t2p_l950_7de07bd2bf_3
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l952_472874aa9d_5
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_51, value_53], 2)
        local_t2p_l960_822107ecc4_54 = _Cell(value_54)
        value_56 = local_t2p_l960_822107ecc4_54
        value_57 = value_56
        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_47, value_48, value_57, "cb", True, True)
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_59
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_6688____a3a70904b1 = False
def fn_chunk_react_virtual_mjs_t2p_fn_6688____a3a70904b1(state, local_t2p_l1390_68d6b882e2_0, local_t2p_l1391_81777cf70c_1, local_t2p_l1392_2607ed0ebc_2, local_t2p_l1393_f40d76a80a_3, local_t2p_l1394_5457be2611_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_6688____a3a70904b1"
    if not _by_value:
        local_t2p_l1391_81777cf70c_1 = local_t2p_l1391_81777cf70c_1._value if not local_t2p_l1391_81777cf70c_1._state else local_t2p_l1391_81777cf70c_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_6688____a3a70904b1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_6688____a3a70904b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_6688____a3a70904b1 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l1395_1bd7a035ca_6 = value_6
        value_8 = local_t2p_l1395_1bd7a035ca_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_b", True, True)
        local_t2p_l1396_0bf571c5f2_11 = value_11
        value_13 = local_t2p_l1396_0bf571c5f2_11
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_c", True, True)
        local_t2p_l1397_5bbd5d7212_16 = value_16
        value_18 = local_t2p_l1397_5bbd5d7212_16
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_19, True)
        value_21 = local_t2p_l1391_81777cf70c_1
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "targetWindow", True)
        local_t2p_l1398_3ea74f2555_22 = value_22
        value_24 = local_t2p_l1395_1bd7a035ca_6
        value_25 = local_t2p_l1398_3ea74f2555_22
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_24, value_25, True)
        value_27 = local_t2p_l1398_3ea74f2555_22
        value_28 = value_27
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_32 = _Cell(value_31)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_30, value_32)
        value_34 = value_33
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_38 = 0.0
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_41 = value_40
            value_37 = value_41
        else:
            value_42 = local_t2p_l1395_1bd7a035ca_6
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "performance", True)
            value_37 = value_44
        local_t2p_l1399_366d1f1bdd_44 = value_37
        value_46 = local_t2p_l1396_0bf571c5f2_11
        value_47 = local_t2p_l1399_366d1f1bdd_44
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_46, value_47, True)
        value_49 = local_t2p_l1399_366d1f1bdd_44
        value_50 = value_49
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_54 = _Cell(value_53)
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_52, value_54)
        value_56 = value_55
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
        if value_58:
            value_60 = 0.0
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_60,))
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_63 = value_62
            value_59 = value_63
        else:
            value_64 = local_t2p_l1396_0bf571c5f2_11
            value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
            value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "now", True)
            value_59 = value_66
        local_t2p_l1400_13202c67ed_66 = value_59
        value_68 = local_t2p_l1397_5bbd5d7212_16
        value_69 = local_t2p_l1400_13202c67ed_66
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_68, value_69, True)
        value_71 = local_t2p_l1400_13202c67ed_66
        value_72 = value_71
        value_73 = value_72
        value_74 = _Cell(value_73)
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_76 = _Cell(value_75)
        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_74, value_76)
        value_78 = value_77
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
        if value_80:
            value_82 = 0.0
            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_82,))
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_85 = value_84
            value_81 = value_85
        else:
            value_86 = local_t2p_l1397_5bbd5d7212_16
            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
            local_t2p_l1401_297f19986d_87 = value_87
            value_89 = local_t2p_l1401_297f19986d_87
            value_90 = "call"
            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_89, value_91, True)
            local_t2p_l1402_bacab908d2_92 = value_92
            value_94 = local_t2p_l1401_297f19986d_87
            value_95 = local_t2p_l1402_bacab908d2_92
            value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_94, value_95, True)
            local_t2p_l1403_a9d081a42f_96 = value_96
            value_98 = local_t2p_l1403_a9d081a42f_96
            value_99 = local_t2p_l1401_297f19986d_87
            value_100 = local_t2p_l1402_bacab908d2_92
            value_101 = local_t2p_l1396_0bf571c5f2_11
            value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101, True)
            value_103 = _Cell(value_102)
            value_104 = _Vector([value_103], 1)
            local_t2p_l1404_188807efad_104 = _Cell(value_104)
            value_106 = local_t2p_l1404_188807efad_104
            value_107 = value_106
            value_108 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_98, value_99, value_100, value_107, True)
            value_109 = value_108
            value_81 = value_109
        local_t2p_l1405_b7bec9590d_109 = value_81
        value_111 = local_t2p_l1405_b7bec9590d_109
        value_112 = value_111.tag
        value_113 = value_112 == 0
        value_114 = value_113
        if not value_113:
            value_115 = local_t2p_l1405_b7bec9590d_109
            value_116 = value_115.tag
            value_117 = value_116 == 1
            value_114 = value_117
        if value_114:
            value_119 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
            local_t2p_l1406_76b3f97177_119 = value_119
            value_121 = local_t2p_l1406_76b3f97177_119
            value_122 = "now"
            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
            value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_121, value_123, True)
            local_t2p_l1407_8ae3dcc2cb_124 = value_124
            value_126 = local_t2p_l1406_76b3f97177_119
            value_127 = local_t2p_l1407_8ae3dcc2cb_124
            value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_126, value_127, True)
            local_t2p_l1408_9f7670c680_128 = value_128
            value_130 = local_t2p_l1408_9f7670c680_128
            value_131 = local_t2p_l1406_76b3f97177_119
            value_132 = local_t2p_l1407_8ae3dcc2cb_124
            value_133 = _Vector([], 0)
            local_t2p_l1409_8ad94046d1_133 = _Cell(value_133)
            value_135 = local_t2p_l1409_8ad94046d1_133
            value_136 = value_135
            value_137 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_130, value_131, value_132, value_136, True)
            value_138 = value_137
            value_118 = value_138
        else:
            value_139 = local_t2p_l1405_b7bec9590d_109
            value_118 = value_139
        value_140 = value_118
        return value_140
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_141
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_7557____60106475fe = False
def fn_chunk_react_virtual_mjs_t2p_fn_7557____60106475fe(state, local_t2p_l1521_01997123cb_0, local_t2p_l1522_212f692a1a_1, local_t2p_l1523_60ece38d42_2, local_t2p_l1524_0d5aecad37_3, local_t2p_l1525_6ce5f32d6a_4, local_t2p_l1526_ae5860fdbb_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_7557____60106475fe"
    if not _by_value:
        local_t2p_l1522_212f692a1a_1 = local_t2p_l1522_212f692a1a_1._value if not local_t2p_l1522_212f692a1a_1._state else local_t2p_l1522_212f692a1a_1.get()
        local_t2p_l1523_60ece38d42_2 = local_t2p_l1523_60ece38d42_2._value if not local_t2p_l1523_60ece38d42_2._state else local_t2p_l1523_60ece38d42_2.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_7557____60106475fe, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_7557____60106475fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_7557____60106475fe = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l1527_b5c3df7bb0_7 = value_7
        value_9 = local_t2p_l1527_b5c3df7bb0_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = local_t2p_l1523_60ece38d42_2
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = _Vector([], 0)
        local_t2p_l1528_573427bb05_15 = _Cell(value_15)
        value_17 = local_t2p_l1528_573427bb05_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_18, "get", True, True)
        local_t2p_l1529_2cdfe32e2a_19 = value_19
        value_21 = local_t2p_l1527_b5c3df7bb0_7
        value_22 = local_t2p_l1529_2cdfe32e2a_19
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_21, value_22, True)
        value_24 = local_t2p_l1529_2cdfe32e2a_19
        value_25 = value_24
        value_26 = value_25
        value_27 = _Cell(value_26)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_29 = _Cell(value_28)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_27, value_29)
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        local_t2p_l1530_bff00b1b89_32 = value_32
        value_34 = local_t2p_l1530_bff00b1b89_32
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_37 = local_t2p_l1530_bff00b1b89_32
            value_36 = value_37
        else:
            value_38 = local_t2p_l1527_b5c3df7bb0_7
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
            local_t2p_l1531_b5bcb4915c_39 = value_39
            value_41 = local_t2p_l1531_b5bcb4915c_39
            value_42 = "disconnect"
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
            value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
            local_t2p_l1532_3de3f6f628_44 = value_44
            value_46 = local_t2p_l1531_b5bcb4915c_39
            value_47 = local_t2p_l1532_3de3f6f628_44
            value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
            local_t2p_l1533_4e7cc570f9_48 = value_48
            value_50 = local_t2p_l1533_4e7cc570f9_48
            value_51 = local_t2p_l1531_b5bcb4915c_39
            value_52 = local_t2p_l1532_3de3f6f628_44
            value_53 = _Vector([], 0)
            local_t2p_l1534_2f0126af09_53 = _Cell(value_53)
            value_55 = local_t2p_l1534_2f0126af09_53
            value_56 = value_55
            value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_56, True)
            value_58 = value_57
            value_36 = value_58
        value_59 = value_36
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l1535_5856fc5108_60 = value_60
        value_62 = local_t2p_l1522_212f692a1a_1
        value_63 = local_t2p_l1535_5856fc5108_60
        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_62, value_63, True)
        value_65 = local_t2p_l1535_5856fc5108_60
        value_66 = value_65
        value_67 = value_66
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_68
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e = False
def fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e(state, local_t2p_l1747_13cc937230_0, local_t2p_l1748_bf64237973_1, local_t2p_l1749_56fde570e9_2, local_t2p_l1750_e488db930d_3, local_t2p_l1751_5e65aafe8c_4, local_t2p_l1752_a379a55461_5, local_t2p_l1753_86c471d44f_6, local_t2p_l1754_c6fa8987d4_7, local_t2p_l1755_fd2098fd46_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e"
    if not _by_value:
        local_t2p_l1747_13cc937230_0 = local_t2p_l1747_13cc937230_0._value if not local_t2p_l1747_13cc937230_0._state else local_t2p_l1747_13cc937230_0.get()
        local_t2p_l1748_bf64237973_1 = local_t2p_l1748_bf64237973_1._value if not local_t2p_l1748_bf64237973_1._state else local_t2p_l1748_bf64237973_1.get()
        local_t2p_l1749_56fde570e9_2 = local_t2p_l1749_56fde570e9_2._value if not local_t2p_l1749_56fde570e9_2._state else local_t2p_l1749_56fde570e9_2.get()
        local_t2p_l1750_e488db930d_3 = local_t2p_l1750_e488db930d_3._value if not local_t2p_l1750_e488db930d_3._state else local_t2p_l1750_e488db930d_3.get()
        local_t2p_l1751_5e65aafe8c_4 = local_t2p_l1751_5e65aafe8c_4._value if not local_t2p_l1751_5e65aafe8c_4._state else local_t2p_l1751_5e65aafe8c_4.get()
        local_t2p_l1752_a379a55461_5 = local_t2p_l1752_a379a55461_5._value if not local_t2p_l1752_a379a55461_5._state else local_t2p_l1752_a379a55461_5.get()
        local_t2p_l1753_86c471d44f_6 = local_t2p_l1753_86c471d44f_6._value if not local_t2p_l1753_86c471d44f_6._state else local_t2p_l1753_86c471d44f_6.get()
        local_t2p_l1755_fd2098fd46_8 = local_t2p_l1755_fd2098fd46_8._value if not local_t2p_l1755_fd2098fd46_8._state else local_t2p_l1755_fd2098fd46_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e, unit_51fda80c043a, unit_8e3a9c397fa9
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        _linked_fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e = True
    try:
        value_10 = local_t2p_l1747_13cc937230_0
        value_11 = local_t2p_l1748_bf64237973_1
        value_12 = local_t2p_l1749_56fde570e9_2
        value_13 = local_t2p_l1750_e488db930d_3
        value_14 = local_t2p_l1751_5e65aafe8c_4
        value_15 = local_t2p_l1755_fd2098fd46_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1752_a379a55461_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l1753_86c471d44f_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1755_fd2098fd46_8
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_fn_7821____1183db5409(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_10830___fbe996882c = False
def fn_chunk_react_virtual_mjs_t2p_call_10830___fbe996882c(state, local_t2p_l1826_6cd1953177_0, local_t2p_l1827_f7662526a7_1, local_t2p_l1828_cf725f22ef_2, local_t2p_l1829_2c9532b21a_3, local_t2p_l1830_6c6df83558_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_10830___fbe996882c"
    if not _by_value:
        local_t2p_l1826_6cd1953177_0 = local_t2p_l1826_6cd1953177_0._value if not local_t2p_l1826_6cd1953177_0._state else local_t2p_l1826_6cd1953177_0.get()
        local_t2p_l1827_f7662526a7_1 = local_t2p_l1827_f7662526a7_1._value if not local_t2p_l1827_f7662526a7_1._state else local_t2p_l1827_f7662526a7_1.get()
        local_t2p_l1828_cf725f22ef_2 = local_t2p_l1828_cf725f22ef_2._value if not local_t2p_l1828_cf725f22ef_2._state else local_t2p_l1828_cf725f22ef_2.get()
        local_t2p_l1830_6c6df83558_4 = local_t2p_l1830_6c6df83558_4._value if not local_t2p_l1830_6c6df83558_4._state else local_t2p_l1830_6c6df83558_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_10830___fbe996882c, unit_4b904c3060f4, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_10830___fbe996882c:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_10830___fbe996882c = True
    try:
        value_6 = local_t2p_l1826_6cd1953177_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1830_6c6df83558_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1827_f7662526a7_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1828_cf725f22ef_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1830_6c6df83558_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_10830____612b578a4e(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_11906____54d4e59c29 = False
def fn_chunk_react_virtual_mjs_t2p_fn_11906____54d4e59c29(state, local_t2p_l1951_7cd0ef6037_0, local_t2p_l1952_f207d3ada9_1, local_t2p_l1953_75368baa4c_2, local_t2p_l1954_9e156839e7_3, local_t2p_l1955_a305959a88_4, local_t2p_l1956_42b7cc1990_5, local_t2p_l1957_1d4b5b89c9_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_11906____54d4e59c29"
    if not _by_value:
        local_t2p_l1952_f207d3ada9_1 = local_t2p_l1952_f207d3ada9_1._value if not local_t2p_l1952_f207d3ada9_1._state else local_t2p_l1952_f207d3ada9_1.get()
        local_t2p_l1957_1d4b5b89c9_6 = local_t2p_l1957_1d4b5b89c9_6._value if not local_t2p_l1957_1d4b5b89c9_6._state else local_t2p_l1957_1d4b5b89c9_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_11906____54d4e59c29, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_11906____54d4e59c29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_11906____54d4e59c29 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prevOffset", False, True)
        local_t2p_l1958_64a041347a_8 = value_8
        value_10 = local_t2p_l1957_1d4b5b89c9_6
        local_t2p_l1959_956617fd9c_10 = _Cell(value_10)
        while True:
            value_12 = True
            if not value_12:
                break
            try:
                value_13 = local_t2p_l1959_956617fd9c_10._value if not local_t2p_l1959_956617fd9c_10._state else local_t2p_l1959_956617fd9c_10.get()
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
                if value_14:
                    value_15 = local_t2p_l1952_f207d3ada9_1
                    value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "_intendedScrollOffset", True)
                    value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_16, value_17, True)
                    value_19 = value_18
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                    local_t2p_l1959_956617fd9c_10._value = value_20
                    local_t2p_l1959_956617fd9c_10._state = 0
                else:
                    raise _Break()
                value_21 = local_t2p_l1959_956617fd9c_10._value if not local_t2p_l1959_956617fd9c_10._state else local_t2p_l1959_956617fd9c_10.get()
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
                if value_22:
                    value_23 = local_t2p_l1956_42b7cc1990_5._value if not local_t2p_l1956_42b7cc1990_5._state else local_t2p_l1956_42b7cc1990_5.get()
                    value_24 = local_t2p_l1952_f207d3ada9_1
                    value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "scrollOffset", True)
                    value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_25, True)
                    value_27 = value_26
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
                    local_t2p_l1959_956617fd9c_10._value = value_28
                    local_t2p_l1959_956617fd9c_10._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_29 = local_t2p_l1959_956617fd9c_10._value if not local_t2p_l1959_956617fd9c_10._state else local_t2p_l1959_956617fd9c_10.get()
        value_30 = value_29
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_32
        else:
            pass
        value_33 = local_t2p_l1952_f207d3ada9_1
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "_intendedScrollOffset", True)
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_35, True)
        value_37 = not (value_36)
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        local_t2p_l1960_1baf76544d_39 = value_39
        value_41 = local_t2p_l1960_1baf76544d_39
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_44 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
            local_t2p_l1961_2b72974e14_44 = value_44
            value_46 = local_t2p_l1961_2b72974e14_44
            value_47 = "abs"
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
            value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_46, value_48, True)
            local_t2p_l1962_a090753d35_49 = value_49
            value_51 = local_t2p_l1961_2b72974e14_44
            value_52 = local_t2p_l1962_a090753d35_49
            value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_51, value_52, True)
            local_t2p_l1963_76f0b6ca26_53 = value_53
            value_55 = local_t2p_l1963_76f0b6ca26_53
            value_56 = local_t2p_l1961_2b72974e14_44
            value_57 = local_t2p_l1962_a090753d35_49
            value_58 = local_t2p_l1956_42b7cc1990_5._value if not local_t2p_l1956_42b7cc1990_5._state else local_t2p_l1956_42b7cc1990_5.get()
            value_59 = local_t2p_l1952_f207d3ada9_1
            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "_intendedScrollOffset", True)
            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_58, value_60, True)
            value_62 = _Cell(value_61)
            value_63 = _Vector([value_62], 1)
            local_t2p_l1964_7d83f17a53_63 = _Cell(value_63)
            value_65 = local_t2p_l1964_7d83f17a53_63
            value_66 = value_65
            value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_55, value_56, value_57, value_66, True)
            value_68 = value_67
            value_69 = 1.5
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_69,))
            value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_68, value_70, "Lt", True)
            value_72 = value_71
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
            value_43 = value_73
        else:
            value_74 = local_t2p_l1960_1baf76544d_39
            value_43 = value_74
        value_75 = value_43
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75, True)
        if value_76:
            value_77 = local_t2p_l1952_f207d3ada9_1
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "_intendedScrollOffset", True)
            local_t2p_l1965_cec1d26e1f_78 = value_78
            value_80 = local_t2p_l1965_cec1d26e1f_78
            local_t2p_l1956_42b7cc1990_5._value = value_80
            local_t2p_l1956_42b7cc1990_5._state = 0
            value_81 = local_t2p_l1965_cec1d26e1f_78
            value_82 = value_81
            value_83 = value_82
        else:
            pass
        value_84 = local_t2p_l1952_f207d3ada9_1
        local_t2p_l1966_03eb18d02c_84 = value_84
        value_86 = "_intendedScrollOffset"
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
        local_t2p_l1967_f4d726422e_87 = value_87
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l1968_aa7fe8e065_89 = value_89
        value_91 = local_t2p_l1966_03eb18d02c_84
        value_92 = local_t2p_l1967_f4d726422e_87
        value_93 = local_t2p_l1968_aa7fe8e065_89
        value_94 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_91, value_92, value_93, True, True)
        value_95 = local_t2p_l1968_aa7fe8e065_89
        value_96 = value_95
        value_97 = value_96
        value_98 = local_t2p_l1952_f207d3ada9_1
        local_t2p_l1969_f58017f353_98 = value_98
        value_100 = "scrollAdjustments"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        local_t2p_l1970_b71adb3bff_101 = value_101
        value_103 = 0.0
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_103,))
        local_t2p_l1971_717629dd55_104 = value_104
        value_106 = local_t2p_l1969_f58017f353_98
        value_107 = local_t2p_l1970_b71adb3bff_101
        value_108 = local_t2p_l1971_717629dd55_104
        value_109 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_106, value_107, value_108, True, True)
        value_110 = local_t2p_l1971_717629dd55_104
        value_111 = value_110
        value_112 = value_111
        value_113 = local_t2p_l1958_64a041347a_8
        value_114 = local_t2p_l1952_f207d3ada9_1
        local_t2p_l1972_777f13de07_114 = value_114
        value_116 = local_t2p_l1972_777f13de07_114
        value_117 = "getScrollOffset"
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
        value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_116, value_118, True)
        local_t2p_l1973_2f094d1985_119 = value_119
        value_121 = local_t2p_l1972_777f13de07_114
        value_122 = local_t2p_l1973_2f094d1985_119
        value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_121, value_122, True)
        local_t2p_l1974_d7cbbe605a_123 = value_123
        value_125 = local_t2p_l1974_d7cbbe605a_123
        value_126 = local_t2p_l1972_777f13de07_114
        value_127 = local_t2p_l1973_2f094d1985_119
        value_128 = _Vector([], 0)
        local_t2p_l1975_bfdb10d27a_128 = _Cell(value_128)
        value_130 = local_t2p_l1975_bfdb10d27a_128
        value_131 = value_130
        value_132 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_125, value_126, value_127, value_131, True)
        value_133 = value_132
        value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_113, value_133, True)
        value_135 = local_t2p_l1952_f207d3ada9_1
        local_t2p_l1976_c970d5e38d_135 = value_135
        value_137 = "scrollDirection"
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
        local_t2p_l1977_65456ad143_138 = value_138
        value_140 = local_t2p_l1957_1d4b5b89c9_6
        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_140, True)
        if value_141:
            value_143 = local_t2p_l1958_64a041347a_8
            value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
            value_145 = local_t2p_l1956_42b7cc1990_5._value if not local_t2p_l1956_42b7cc1990_5._state else local_t2p_l1956_42b7cc1990_5.get()
            value_146 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_144, value_145, True)
            value_147 = value_146
            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_147,))
            value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_148, True)
            if value_149:
                value_151 = local_t2p_l1952_f207d3ada9_1
                value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "scrollDirection", True)
                value_150 = value_152
            else:
                value_153 = local_t2p_l1958_64a041347a_8
                value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
                value_155 = local_t2p_l1956_42b7cc1990_5._value if not local_t2p_l1956_42b7cc1990_5._state else local_t2p_l1956_42b7cc1990_5.get()
                value_156 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_154, value_155, "Lt", True)
                value_157 = value_156
                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
                value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_158, True)
                if value_159:
                    value_161 = "forward"
                    value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                    value_160 = value_162
                else:
                    value_163 = "backward"
                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                    value_160 = value_164
                value_150 = value_160
            value_142 = value_150
        else:
            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_142 = value_165
        local_t2p_l1978_833417d2ba_165 = value_142
        value_167 = local_t2p_l1976_c970d5e38d_135
        value_168 = local_t2p_l1977_65456ad143_138
        value_169 = local_t2p_l1978_833417d2ba_165
        value_170 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_167, value_168, value_169, True, True)
        value_171 = local_t2p_l1978_833417d2ba_165
        value_172 = value_171
        value_173 = value_172
        value_174 = local_t2p_l1952_f207d3ada9_1
        local_t2p_l1979_35e71cff7b_174 = value_174
        value_176 = "scrollOffset"
        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
        local_t2p_l1980_83959ea4b5_177 = value_177
        value_179 = local_t2p_l1956_42b7cc1990_5._value if not local_t2p_l1956_42b7cc1990_5._state else local_t2p_l1956_42b7cc1990_5.get()
        local_t2p_l1981_c0379a5fc1_179 = value_179
        value_181 = local_t2p_l1979_35e71cff7b_174
        value_182 = local_t2p_l1980_83959ea4b5_177
        value_183 = local_t2p_l1981_c0379a5fc1_179
        value_184 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_181, value_182, value_183, True, True)
        value_185 = local_t2p_l1981_c0379a5fc1_179
        value_186 = value_185
        value_187 = value_186
        value_188 = local_t2p_l1952_f207d3ada9_1
        local_t2p_l1982_6cf48d280e_188 = value_188
        value_190 = "isScrolling"
        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
        local_t2p_l1983_bde9d906fe_191 = value_191
        value_193 = local_t2p_l1957_1d4b5b89c9_6
        local_t2p_l1984_2b51bcf4b0_193 = value_193
        value_195 = local_t2p_l1982_6cf48d280e_188
        value_196 = local_t2p_l1983_bde9d906fe_191
        value_197 = local_t2p_l1984_2b51bcf4b0_193
        value_198 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_195, value_196, value_197, True, True)
        value_199 = local_t2p_l1984_2b51bcf4b0_193
        value_200 = value_199
        value_201 = value_200
        value_202 = local_t2p_l1952_f207d3ada9_1
        local_t2p_l1985_5cf8a280ac_202 = value_202
        value_204 = local_t2p_l1985_5cf8a280ac_202
        value_205 = "_flushIosDeferredIfReady"
        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
        value_207 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_204, value_206, True)
        local_t2p_l1986_f10bbc911d_207 = value_207
        value_209 = local_t2p_l1985_5cf8a280ac_202
        value_210 = local_t2p_l1986_f10bbc911d_207
        value_211 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_209, value_210, True)
        local_t2p_l1987_b6d538e9cc_211 = value_211
        value_213 = local_t2p_l1987_b6d538e9cc_211
        value_214 = local_t2p_l1985_5cf8a280ac_202
        value_215 = local_t2p_l1986_f10bbc911d_207
        value_216 = _Vector([], 0)
        local_t2p_l1988_484bf9175f_216 = _Cell(value_216)
        value_218 = local_t2p_l1988_484bf9175f_216
        value_219 = value_218
        value_220 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_213, value_214, value_215, value_219, True)
        value_221 = value_220
        value_222 = local_t2p_l1952_f207d3ada9_1
        value_223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_222, "scrollState", True)
        value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_223, True)
        if value_224:
            value_225 = local_t2p_l1952_f207d3ada9_1
            local_t2p_l1989_b097d7e915_225 = value_225
            value_227 = local_t2p_l1989_b097d7e915_225
            value_228 = "scheduleScrollReconcile"
            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
            value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_227, value_229, True)
            local_t2p_l1990_3d7817d003_230 = value_230
            value_232 = local_t2p_l1989_b097d7e915_225
            value_233 = local_t2p_l1990_3d7817d003_230
            value_234 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_232, value_233, True)
            local_t2p_l1991_c8a5228dd7_234 = value_234
            value_236 = local_t2p_l1991_c8a5228dd7_234
            value_237 = local_t2p_l1989_b097d7e915_225
            value_238 = local_t2p_l1990_3d7817d003_230
            value_239 = _Vector([], 0)
            local_t2p_l1992_067d0656f1_239 = _Cell(value_239)
            value_241 = local_t2p_l1992_067d0656f1_239
            value_242 = value_241
            value_243 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_236, value_237, value_238, value_242, True)
            value_244 = value_243
        else:
            pass
        value_245 = local_t2p_l1952_f207d3ada9_1
        local_t2p_l1993_5c4acc44af_245 = value_245
        value_247 = local_t2p_l1993_5c4acc44af_245
        value_248 = "maybeNotify"
        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
        value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_247, value_249, True)
        local_t2p_l1994_71b75ba5a0_250 = value_250
        value_252 = local_t2p_l1993_5c4acc44af_245
        value_253 = local_t2p_l1994_71b75ba5a0_250
        value_254 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_252, value_253, True)
        local_t2p_l1995_68253e7ea1_254 = value_254
        value_256 = local_t2p_l1995_68253e7ea1_254
        value_257 = local_t2p_l1993_5c4acc44af_245
        value_258 = local_t2p_l1994_71b75ba5a0_250
        value_259 = _Vector([], 0)
        local_t2p_l1996_356c446084_259 = _Cell(value_259)
        value_261 = local_t2p_l1996_356c446084_259
        value_262 = value_261
        value_263 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_256, value_257, value_258, value_262, True)
        value_264 = value_263
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_265
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_14842____6909350ae3 = False
def fn_chunk_react_virtual_mjs_t2p_fn_14842____6909350ae3(state, local_t2p_l2300_4d77deacbf_0, local_t2p_l2301_c96c311476_1, local_t2p_l2302_1c26a75962_2, local_t2p_l2303_3138060387_3, local_t2p_l2304_d2981250c3_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_14842____6909350ae3"
    if not _by_value:
        local_t2p_l2301_c96c311476_1 = local_t2p_l2301_c96c311476_1._value if not local_t2p_l2301_c96c311476_1._state else local_t2p_l2301_c96c311476_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_14842____6909350ae3, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_14842____6909350ae3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_14842____6909350ae3 = True
    try:
        value_6 = local_t2p_l2301_c96c311476_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "options", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "enabled", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        value_10 = not (value_9)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_14 = local_t2p_l2301_c96c311476_1
            local_t2p_l2305_2b7feb29ae_14 = value_14
            value_16 = "scrollOffset"
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
            local_t2p_l2306_b959f12cc5_17 = value_17
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l2307_84702502d9_19 = value_19
            value_21 = local_t2p_l2305_2b7feb29ae_14
            value_22 = local_t2p_l2306_b959f12cc5_17
            value_23 = local_t2p_l2307_84702502d9_19
            value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_21, value_22, value_23, True, True)
            value_25 = local_t2p_l2307_84702502d9_19
            value_26 = value_25
            value_27 = value_26
            value_28 = 0.0
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
            return value_29
        else:
            pass
        value_30 = local_t2p_l2301_c96c311476_1
        local_t2p_l2308_5d6e7580c6_30 = value_30
        value_32 = "scrollOffset"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        local_t2p_l2309_38f76ef0db_33 = value_33
        value_35 = local_t2p_l2301_c96c311476_1
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "scrollOffset", True)
        local_t2p_l2310_c8dde78b63_36 = value_36
        value_38 = local_t2p_l2310_c8dde78b63_36
        value_39 = value_38.tag
        value_40 = value_39 == 0
        value_41 = value_40
        if not value_40:
            value_42 = local_t2p_l2310_c8dde78b63_36
            value_43 = value_42.tag
            value_44 = value_43 == 1
            value_41 = value_44
        if value_41:
            value_46 = local_t2p_l2301_c96c311476_1
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "options", True)
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "initialOffset", True)
            value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_48, True)
            value_50 = value_49
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
            value_52 = "function"
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
            value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_51, value_53, True)
            value_55 = value_54
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
            if value_57:
                value_59 = local_t2p_l2301_c96c311476_1
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "options", True)
                local_t2p_l2311_e24e86dba7_60 = value_60
                value_62 = local_t2p_l2311_e24e86dba7_60
                value_63 = "initialOffset"
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
                local_t2p_l2312_39f143f72d_65 = value_65
                value_67 = local_t2p_l2311_e24e86dba7_60
                value_68 = local_t2p_l2312_39f143f72d_65
                value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
                local_t2p_l2313_f76e56e56b_69 = value_69
                value_71 = local_t2p_l2313_f76e56e56b_69
                value_72 = local_t2p_l2311_e24e86dba7_60
                value_73 = local_t2p_l2312_39f143f72d_65
                value_74 = _Vector([], 0)
                local_t2p_l2314_7dab02c903_74 = _Cell(value_74)
                value_76 = local_t2p_l2314_7dab02c903_74
                value_77 = value_76
                value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_77, True)
                value_79 = value_78
                value_58 = value_79
            else:
                value_80 = local_t2p_l2301_c96c311476_1
                value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "options", True)
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, "initialOffset", True)
                value_58 = value_82
            value_45 = value_58
        else:
            value_83 = local_t2p_l2310_c8dde78b63_36
            value_45 = value_83
        value_84 = value_45
        local_t2p_l2315_05af16211f_84 = value_84
        value_86 = local_t2p_l2308_5d6e7580c6_30
        value_87 = local_t2p_l2309_38f76ef0db_33
        value_88 = local_t2p_l2315_05af16211f_84
        value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_86, value_87, value_88, True, True)
        value_90 = local_t2p_l2315_05af16211f_84
        value_91 = value_90
        value_92 = value_91
        value_93 = local_t2p_l2301_c96c311476_1
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "scrollOffset", True)
        return value_94
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_95
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835 = False
def fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835(state, local_t2p_l2701_0416e5801a_0, local_t2p_l2702_74a5f46753_1, local_t2p_l2703_35e1611b86_2, local_t2p_l2704_e3d5486f4a_3, local_t2p_l2705_9b2d67f8e4_4, local_t2p_l2706_55f5b296e8_5, local_t2p_l2707_133509a3b6_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835"
    if not _by_value:
        local_t2p_l2701_0416e5801a_0 = local_t2p_l2701_0416e5801a_0._value if not local_t2p_l2701_0416e5801a_0._state else local_t2p_l2701_0416e5801a_0.get()
        local_t2p_l2702_74a5f46753_1 = local_t2p_l2702_74a5f46753_1._value if not local_t2p_l2702_74a5f46753_1._state else local_t2p_l2702_74a5f46753_1.get()
        local_t2p_l2703_35e1611b86_2 = local_t2p_l2703_35e1611b86_2._value if not local_t2p_l2703_35e1611b86_2._state else local_t2p_l2703_35e1611b86_2.get()
        local_t2p_l2704_e3d5486f4a_3 = local_t2p_l2704_e3d5486f4a_3._value if not local_t2p_l2704_e3d5486f4a_3._state else local_t2p_l2704_e3d5486f4a_3.get()
        local_t2p_l2705_9b2d67f8e4_4 = local_t2p_l2705_9b2d67f8e4_4._value if not local_t2p_l2705_9b2d67f8e4_4._state else local_t2p_l2705_9b2d67f8e4_4.get()
        local_t2p_l2707_133509a3b6_6 = local_t2p_l2707_133509a3b6_6._value if not local_t2p_l2707_133509a3b6_6._state else local_t2p_l2707_133509a3b6_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835, unit_4b904c3060f4, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835 = True
    try:
        value_8 = local_t2p_l2701_0416e5801a_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2702_74a5f46753_1
        value_11 = local_t2p_l2703_35e1611b86_2
        value_12 = local_t2p_l2707_133509a3b6_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2704_e3d5486f4a_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2705_9b2d67f8e4_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l2707_133509a3b6_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = local_t2p_l2707_133509a3b6_6
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = local_t2p_l2707_133509a3b6_6
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 2.0, True)
        value_24 = local_t2p_l2707_133509a3b6_6
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, 3.0, True)
        value_26 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_19057____dfa61b5803(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, True)
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_19879____52dbbb5277 = False
def fn_chunk_react_virtual_mjs_t2p_fn_19879____52dbbb5277(state, local_t2p_l2763_b1d3a21de2_0, local_t2p_l2764_72bd61a0ff_1, local_t2p_l2765_0ccec465b3_2, local_t2p_l2766_626e1d221d_3, local_t2p_l2767_ae24c9406f_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_19879____52dbbb5277"
    if not _by_value:
        local_t2p_l2764_72bd61a0ff_1 = local_t2p_l2764_72bd61a0ff_1._value if not local_t2p_l2764_72bd61a0ff_1._state else local_t2p_l2764_72bd61a0ff_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_19879____52dbbb5277, unit_a3f5c78ce292
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_19879____52dbbb5277:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_19879____52dbbb5277 = True
    try:
        value_6 = local_t2p_l2764_72bd61a0ff_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "options", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "debug", True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662 = False
def fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662(state, local_t2p_l2833_48273588a6_0, local_t2p_l2834_9e271826bf_1, local_t2p_l2835_b54cb63013_2, local_t2p_l2836_8b350e58bf_3, local_t2p_l2837_08f82a80b7_4, local_t2p_l2838_670635f262_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662"
    if not _by_value:
        local_t2p_l2833_48273588a6_0 = local_t2p_l2833_48273588a6_0._value if not local_t2p_l2833_48273588a6_0._state else local_t2p_l2833_48273588a6_0.get()
        local_t2p_l2834_9e271826bf_1 = local_t2p_l2834_9e271826bf_1._value if not local_t2p_l2834_9e271826bf_1._state else local_t2p_l2834_9e271826bf_1.get()
        local_t2p_l2835_b54cb63013_2 = local_t2p_l2835_b54cb63013_2._value if not local_t2p_l2835_b54cb63013_2._state else local_t2p_l2835_b54cb63013_2.get()
        local_t2p_l2836_8b350e58bf_3 = local_t2p_l2836_8b350e58bf_3._value if not local_t2p_l2836_8b350e58bf_3._state else local_t2p_l2836_8b350e58bf_3.get()
        local_t2p_l2838_670635f262_5 = local_t2p_l2838_670635f262_5._value if not local_t2p_l2838_670635f262_5._state else local_t2p_l2838_670635f262_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662, unit_51fda80c043a, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662 = True
    try:
        value_7 = local_t2p_l2833_48273588a6_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2834_9e271826bf_1
        value_10 = local_t2p_l2838_670635f262_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2835_b54cb63013_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2836_8b350e58bf_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2838_670635f262_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_20200____cb1285f19e(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078 = False
def fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078(state, local_t2p_l2854_057b14c808_0, local_t2p_l2855_6f52219a3d_1, local_t2p_l2856_5d0ed34e59_2, local_t2p_l2857_f78e45654b_3, local_t2p_l2858_a5ea0523f1_4, local_t2p_l2859_3c82ec4b61_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078"
    if not _by_value:
        local_t2p_l2854_057b14c808_0 = local_t2p_l2854_057b14c808_0._value if not local_t2p_l2854_057b14c808_0._state else local_t2p_l2854_057b14c808_0.get()
        local_t2p_l2855_6f52219a3d_1 = local_t2p_l2855_6f52219a3d_1._value if not local_t2p_l2855_6f52219a3d_1._state else local_t2p_l2855_6f52219a3d_1.get()
        local_t2p_l2856_5d0ed34e59_2 = local_t2p_l2856_5d0ed34e59_2._value if not local_t2p_l2856_5d0ed34e59_2._state else local_t2p_l2856_5d0ed34e59_2.get()
        local_t2p_l2857_f78e45654b_3 = local_t2p_l2857_f78e45654b_3._value if not local_t2p_l2857_f78e45654b_3._state else local_t2p_l2857_f78e45654b_3.get()
        local_t2p_l2859_3c82ec4b61_5 = local_t2p_l2859_3c82ec4b61_5._value if not local_t2p_l2859_3c82ec4b61_5._state else local_t2p_l2859_3c82ec4b61_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078, unit_30ef3e2726d9, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_20800___85542bb078 = True
    try:
        value_7 = local_t2p_l2854_057b14c808_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2855_6f52219a3d_1
        value_10 = local_t2p_l2859_3c82ec4b61_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2856_5d0ed34e59_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2857_f78e45654b_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2859_3c82ec4b61_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l2859_3c82ec4b61_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb(state, value_8, value_9, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642 = False
def fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642(state, local_t2p_l3138_40c572acc3_0, local_t2p_l3139_1c128a7f5b_1, local_t2p_l3140_e1b1d42ad3_2, local_t2p_l3141_d6bdd36336_3, local_t2p_l3142_26e6b42e41_4, local_t2p_l3143_0c6658a7c8_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642"
    if not _by_value:
        local_t2p_l3138_40c572acc3_0 = local_t2p_l3138_40c572acc3_0._value if not local_t2p_l3138_40c572acc3_0._state else local_t2p_l3138_40c572acc3_0.get()
        local_t2p_l3139_1c128a7f5b_1 = local_t2p_l3139_1c128a7f5b_1._value if not local_t2p_l3139_1c128a7f5b_1._state else local_t2p_l3139_1c128a7f5b_1.get()
        local_t2p_l3140_e1b1d42ad3_2 = local_t2p_l3140_e1b1d42ad3_2._value if not local_t2p_l3140_e1b1d42ad3_2._state else local_t2p_l3140_e1b1d42ad3_2.get()
        local_t2p_l3141_d6bdd36336_3 = local_t2p_l3141_d6bdd36336_3._value if not local_t2p_l3141_d6bdd36336_3._state else local_t2p_l3141_d6bdd36336_3.get()
        local_t2p_l3143_0c6658a7c8_5 = local_t2p_l3143_0c6658a7c8_5._value if not local_t2p_l3143_0c6658a7c8_5._state else local_t2p_l3143_0c6658a7c8_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642 = True
    try:
        value_7 = local_t2p_l3138_40c572acc3_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3139_1c128a7f5b_1
        value_10 = local_t2p_l3143_0c6658a7c8_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3140_e1b1d42ad3_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3141_d6bdd36336_3
        value_15 = _Cell(value_14)
        value_16 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_23652____5b5c3145ce(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e = False
def fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e(state, local_t2p_l3250_07b3ddc1e1_0, local_t2p_l3251_10fe7ea290_1, local_t2p_l3252_199b5cb9bc_2, local_t2p_l3253_937408518c_3, local_t2p_l3254_959eb5e5ea_4, local_t2p_l3255_b5ae313434_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e"
    if not _by_value:
        local_t2p_l3250_07b3ddc1e1_0 = local_t2p_l3250_07b3ddc1e1_0._value if not local_t2p_l3250_07b3ddc1e1_0._state else local_t2p_l3250_07b3ddc1e1_0.get()
        local_t2p_l3251_10fe7ea290_1 = local_t2p_l3251_10fe7ea290_1._value if not local_t2p_l3251_10fe7ea290_1._state else local_t2p_l3251_10fe7ea290_1.get()
        local_t2p_l3252_199b5cb9bc_2 = local_t2p_l3252_199b5cb9bc_2._value if not local_t2p_l3252_199b5cb9bc_2._state else local_t2p_l3252_199b5cb9bc_2.get()
        local_t2p_l3253_937408518c_3 = local_t2p_l3253_937408518c_3._value if not local_t2p_l3253_937408518c_3._state else local_t2p_l3253_937408518c_3.get()
        local_t2p_l3255_b5ae313434_5 = local_t2p_l3255_b5ae313434_5._value if not local_t2p_l3255_b5ae313434_5._state else local_t2p_l3255_b5ae313434_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e, unit_30ef3e2726d9, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e = True
    try:
        value_7 = local_t2p_l3250_07b3ddc1e1_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3251_10fe7ea290_1
        value_10 = local_t2p_l3255_b5ae313434_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3252_199b5cb9bc_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3253_937408518c_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l3255_b5ae313434_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3255_b5ae313434_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l3255_b5ae313434_5
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 2.0, True)
        value_24 = unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6(state, value_8, value_9, value_11, value_13, value_15, value_18, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_30073____21c585c07d = False
def fn_chunk_react_virtual_mjs_t2p_fn_30073____21c585c07d(state, local_t2p_l3919_3be00460d1_0, local_t2p_l3920_6a8fe6e781_1, local_t2p_l3921_6d73e42237_2, local_t2p_l3922_792b88b390_3, local_t2p_l3923_2cd0086d05_4, local_t2p_l3924_56a3c0dc2f_5, local_t2p_l3925_0268c070cf_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_30073____21c585c07d"
    if not _by_value:
        local_t2p_l3924_56a3c0dc2f_5 = local_t2p_l3924_56a3c0dc2f_5._value if not local_t2p_l3924_56a3c0dc2f_5._state else local_t2p_l3924_56a3c0dc2f_5.get()
        local_t2p_l3925_0268c070cf_6 = local_t2p_l3925_0268c070cf_6._value if not local_t2p_l3925_0268c070cf_6._state else local_t2p_l3925_0268c070cf_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_30073____21c585c07d, unit_58f9b655bc45, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_30073____21c585c07d:
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_30073____21c585c07d = True
    try:
        while True:
            value_8 = local_t2p_l3922_792b88b390_3._value if not local_t2p_l3922_792b88b390_3._state else local_t2p_l3922_792b88b390_3.get()
            value_9 = local_t2p_l3923_2cd0086d05_4._value if not local_t2p_l3923_2cd0086d05_4._state else local_t2p_l3923_2cd0086d05_4.get()
            value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_8, value_9, "Le", True)
            value_11 = value_10
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "middle", False, True)
                local_t2p_l3926_00f29244ab_15 = value_15
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "currentValue", False, True)
                local_t2p_l3927_6869456310_17 = value_17
                value_19 = local_t2p_l3926_00f29244ab_15
                value_20 = local_t2p_l3922_792b88b390_3._value if not local_t2p_l3922_792b88b390_3._state else local_t2p_l3922_792b88b390_3.get()
                value_21 = local_t2p_l3923_2cd0086d05_4._value if not local_t2p_l3923_2cd0086d05_4._state else local_t2p_l3923_2cd0086d05_4.get()
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_20, value_21, True)
                value_23 = 2.0
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
                value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_22, value_24, True)
                value_26 = 0.0
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                value_28 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_25, value_27, True)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_28, True)
                value_30 = local_t2p_l3927_6869456310_17
                value_31 = local_t2p_l3924_56a3c0dc2f_5
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_33 = local_t2p_l3926_00f29244ab_15
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
                value_35 = _Cell(value_34)
                value_36 = _Vector([value_35], 1)
                local_t2p_l3928_f2c62d2414_36 = _Cell(value_36)
                value_38 = local_t2p_l3928_f2c62d2414_36
                value_39 = value_38
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_39, "getCurrentValue", True, True)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_40, True)
                value_42 = local_t2p_l3927_6869456310_17
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
                value_44 = local_t2p_l3925_0268c070cf_6
                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_43, value_44, "Lt", True)
                value_46 = value_45
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
                if value_48:
                    value_49 = local_t2p_l3926_00f29244ab_15
                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
                    value_51 = 1.0
                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
                    value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_52, True)
                    local_t2p_l3929_6d9f9ca0a4_53 = value_53
                    value_55 = local_t2p_l3929_6d9f9ca0a4_53
                    local_t2p_l3922_792b88b390_3._value = value_55
                    local_t2p_l3922_792b88b390_3._state = 0
                    value_56 = local_t2p_l3929_6d9f9ca0a4_53
                    value_57 = value_56
                    value_58 = value_57
                else:
                    value_59 = local_t2p_l3927_6869456310_17
                    value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
                    value_61 = local_t2p_l3925_0268c070cf_6
                    value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_60, value_61, "Gt", True)
                    value_63 = value_62
                    value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64, True)
                    if value_65:
                        value_66 = local_t2p_l3926_00f29244ab_15
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
                        value_68 = 1.0
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_67, value_69, True)
                        local_t2p_l3930_34f29d16fc_70 = value_70
                        value_72 = local_t2p_l3930_34f29d16fc_70
                        local_t2p_l3923_2cd0086d05_4._value = value_72
                        local_t2p_l3923_2cd0086d05_4._state = 0
                        value_73 = local_t2p_l3930_34f29d16fc_70
                        value_74 = value_73
                        value_75 = value_74
                    else:
                        value_76 = local_t2p_l3926_00f29244ab_15
                        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
                        return value_77
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_78 = local_t2p_l3922_792b88b390_3._value if not local_t2p_l3922_792b88b390_3._state else local_t2p_l3922_792b88b390_3.get()
        value_79 = 0.0
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_79,))
        value_81 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_78, value_80, "Gt", True)
        value_82 = value_81
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_83, True)
        if value_84:
            value_85 = local_t2p_l3922_792b88b390_3._value if not local_t2p_l3922_792b88b390_3._state else local_t2p_l3922_792b88b390_3.get()
            value_86 = 1.0
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_86,))
            value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_85, value_87, True)
            return value_88
        else:
            value_89 = 0.0
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
            return value_90
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_91
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32236____c2e6a60055 = False
def fn_chunk_react_virtual_mjs_t2p_fn_32236____c2e6a60055(state, local_t2p_l4016_97cbceb547_0, local_t2p_l4017_fed8cff19c_1, local_t2p_l4018_88131d7806_2, local_t2p_l4019_610aa29589_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32236____c2e6a60055"
    if not _by_value:
        local_t2p_l4016_97cbceb547_0 = local_t2p_l4016_97cbceb547_0._value if not local_t2p_l4016_97cbceb547_0._state else local_t2p_l4016_97cbceb547_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32236____c2e6a60055, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32236____c2e6a60055:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32236____c2e6a60055 = True
    try:
        value_5 = local_t2p_l4016_97cbceb547_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f = False
def fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f(state, local_t2p_l4038_ef8d4a3a99_0, local_t2p_l4039_d88dae1636_1, local_t2p_l4040_4a9909cdee_2, local_t2p_l4041_0ab93b487e_3, local_t2p_l4042_2cf130ce05_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f"
    if not _by_value:
        local_t2p_l4038_ef8d4a3a99_0 = local_t2p_l4038_ef8d4a3a99_0._value if not local_t2p_l4038_ef8d4a3a99_0._state else local_t2p_l4038_ef8d4a3a99_0.get()
        local_t2p_l4039_d88dae1636_1 = local_t2p_l4039_d88dae1636_1._value if not local_t2p_l4039_d88dae1636_1._state else local_t2p_l4039_d88dae1636_1.get()
        local_t2p_l4040_4a9909cdee_2 = local_t2p_l4040_4a9909cdee_2._value if not local_t2p_l4040_4a9909cdee_2._state else local_t2p_l4040_4a9909cdee_2.get()
        local_t2p_l4042_2cf130ce05_4 = local_t2p_l4042_2cf130ce05_4._value if not local_t2p_l4042_2cf130ce05_4._state else local_t2p_l4042_2cf130ce05_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f = True
    try:
        value_6 = local_t2p_l4038_ef8d4a3a99_0
        value_7 = local_t2p_l4042_2cf130ce05_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l4039_d88dae1636_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4040_4a9909cdee_2
        value_12 = _Cell(value_11)
        value_13 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
