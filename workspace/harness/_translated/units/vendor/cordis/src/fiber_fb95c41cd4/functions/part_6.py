# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_15_8b4840f47d = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_15_8b4840f47d(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_15_8b4840f47d"
    if not _by_value:
        local_t2p_l115_7d3eede67d_3 = local_t2p_l115_7d3eede67d_3._value if not local_t2p_l115_7d3eede67d_3._state else local_t2p_l115_7d3eede67d_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_15_8b4840f47d, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_15_8b4840f47d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_15_8b4840f47d = True
    try:
        value_5 = local_t2p_l115_7d3eede67d_3
        local_t2p_l116_1b5eaeac14_5 = value_5
        value_7 = local_t2p_l116_1b5eaeac14_5
        value_8 = value_7.tag
        value_9 = value_8 == 0
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l116_1b5eaeac14_5
            value_12 = value_11.tag
            value_13 = value_12 == 1
            value_10 = value_13
        if value_10:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_14 = value_15
        else:
            value_16 = local_t2p_l116_1b5eaeac14_5
            value_17 = state.global_vendor_cordis_src_fiber_ts_kValidationEr_f38983d647
            value_17 = value_17._value if not value_17._state else value_17.get()
            value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_17, "kValidationError", True)
            value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_16, value_18, True)
            value_14 = value_19
        value_20 = value_14
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        value_22 = not (value_21)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        value_26 = not (value_25)
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
        return value_28
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2, local_t2p_l120_83e9545801_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732"
    if not _by_value:
        local_t2p_l117_eddef7ff3e_0 = local_t2p_l117_eddef7ff3e_0._value if not local_t2p_l117_eddef7ff3e_0._state else local_t2p_l117_eddef7ff3e_0.get()
        local_t2p_l118_0f6ac37989_1 = local_t2p_l118_0f6ac37989_1._value if not local_t2p_l118_0f6ac37989_1._state else local_t2p_l118_0f6ac37989_1.get()
        local_t2p_l119_ee62bc8e3f_2 = local_t2p_l119_ee62bc8e3f_2._value if not local_t2p_l119_ee62bc8e3f_2._state else local_t2p_l119_ee62bc8e3f_2.get()
        local_t2p_l120_83e9545801_3 = local_t2p_l120_83e9545801_3._value if not local_t2p_l120_83e9545801_3._state else local_t2p_l120_83e9545801_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1546_d64cfaa732 = True
    try:
        value_5 = local_t2p_l117_eddef7ff3e_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l119_ee62bc8e3f_2
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l118_0f6ac37989_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l120_83e9545801_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_vendor_cordis_src_fiber_ts_t2p_method_15_8b4840f47d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c(state, local_t2p_l176_e12fe5541c_0, local_t2p_l177_6943ff4e80_1, local_t2p_l178_3fae759af4_2, local_t2p_l179_3f91bb9e57_3, local_t2p_l180_1b5db7117d_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c"
    if not _by_value:
        local_t2p_l176_e12fe5541c_0 = local_t2p_l176_e12fe5541c_0._value if not local_t2p_l176_e12fe5541c_0._state else local_t2p_l176_e12fe5541c_0.get()
        local_t2p_l177_6943ff4e80_1 = local_t2p_l177_6943ff4e80_1._value if not local_t2p_l177_6943ff4e80_1._state else local_t2p_l177_6943ff4e80_1.get()
        local_t2p_l178_3fae759af4_2 = local_t2p_l178_3fae759af4_2._value if not local_t2p_l178_3fae759af4_2._state else local_t2p_l178_3fae759af4_2.get()
        local_t2p_l180_1b5db7117d_4 = local_t2p_l180_1b5db7117d_4._value if not local_t2p_l180_1b5db7117d_4._state else local_t2p_l180_1b5db7117d_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c, unit_51fda80c043a, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1091_39db95ea1c = True
    try:
        value_6 = local_t2p_l176_e12fe5541c_0
        value_7 = local_t2p_l180_1b5db7117d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l177_6943ff4e80_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l178_3fae759af4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l180_1b5db7117d_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1491_c01425748a = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1491_c01425748a(state, local_t2p_l371_6ecd3c440e_0, local_t2p_l372_e9c71ca793_1, local_t2p_l373_fd1ef3ff75_2, local_t2p_l374_9ec5c4477e_3, local_t2p_l375_d66d67585e_4, local_t2p_l376_fb16f85676_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1491_c01425748a"
    if not _by_value:
        local_t2p_l371_6ecd3c440e_0 = local_t2p_l371_6ecd3c440e_0._value if not local_t2p_l371_6ecd3c440e_0._state else local_t2p_l371_6ecd3c440e_0.get()
        local_t2p_l372_e9c71ca793_1 = local_t2p_l372_e9c71ca793_1._value if not local_t2p_l372_e9c71ca793_1._state else local_t2p_l372_e9c71ca793_1.get()
        local_t2p_l373_fd1ef3ff75_2 = local_t2p_l373_fd1ef3ff75_2._value if not local_t2p_l373_fd1ef3ff75_2._state else local_t2p_l373_fd1ef3ff75_2.get()
        local_t2p_l374_9ec5c4477e_3 = local_t2p_l374_9ec5c4477e_3._value if not local_t2p_l374_9ec5c4477e_3._state else local_t2p_l374_9ec5c4477e_3.get()
        local_t2p_l376_fb16f85676_5 = local_t2p_l376_fb16f85676_5._value if not local_t2p_l376_fb16f85676_5._state else local_t2p_l376_fb16f85676_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1491_c01425748a, unit_46d50e75275d, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1491_c01425748a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1491_c01425748a = True
    try:
        value_7 = local_t2p_l371_6ecd3c440e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l372_e9c71ca793_1
        value_10 = local_t2p_l376_fb16f85676_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l373_fd1ef3ff75_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l374_9ec5c4477e_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l376_fb16f85676_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_fn_14914__b55eed8716(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f244cfb044 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_f244cfb044(state, local_t2p_l459_f025a8fe43_0, local_t2p_l460_9b507ad7c4_1, local_t2p_l461_2459c399db_2, local_t2p_l462_8dbc4a143e_3, local_t2p_l463_04970c883d_4, local_t2p_l464_06b95a23fa_5, local_t2p_l465_674f3ec0aa_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_f244cfb044"
    if not _by_value:
        local_t2p_l459_f025a8fe43_0 = local_t2p_l459_f025a8fe43_0._value if not local_t2p_l459_f025a8fe43_0._state else local_t2p_l459_f025a8fe43_0.get()
        local_t2p_l460_9b507ad7c4_1 = local_t2p_l460_9b507ad7c4_1._value if not local_t2p_l460_9b507ad7c4_1._state else local_t2p_l460_9b507ad7c4_1.get()
        local_t2p_l461_2459c399db_2 = local_t2p_l461_2459c399db_2._value if not local_t2p_l461_2459c399db_2._state else local_t2p_l461_2459c399db_2.get()
        local_t2p_l462_8dbc4a143e_3 = local_t2p_l462_8dbc4a143e_3._value if not local_t2p_l462_8dbc4a143e_3._state else local_t2p_l462_8dbc4a143e_3.get()
        local_t2p_l463_04970c883d_4 = local_t2p_l463_04970c883d_4._value if not local_t2p_l463_04970c883d_4._state else local_t2p_l463_04970c883d_4.get()
        local_t2p_l464_06b95a23fa_5 = local_t2p_l464_06b95a23fa_5._value if not local_t2p_l464_06b95a23fa_5._state else local_t2p_l464_06b95a23fa_5.get()
        local_t2p_l465_674f3ec0aa_6 = local_t2p_l465_674f3ec0aa_6._value if not local_t2p_l465_674f3ec0aa_6._state else local_t2p_l465_674f3ec0aa_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f244cfb044, unit_7d0fb497d195, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f244cfb044:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_f244cfb044 = True
    try:
        value_8 = local_t2p_l465_674f3ec0aa_6
        value_9 = local_t2p_l459_f025a8fe43_0
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "epoch", True)
        value_11 = local_t2p_l460_9b507ad7c4_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_12, True)
        value_14 = not (value_13)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_16, True)
        value_18 = local_t2p_l465_674f3ec0aa_6
        value_19 = local_t2p_l459_f025a8fe43_0
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l460_9b507ad7c4_1
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l461_2459c399db_2
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l462_8dbc4a143e_3
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l463_04970c883d_4
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l464_06b95a23fa_5
        value_30 = _Cell(value_29)
        def value_31(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                value_34 = _Cell(value_33)
                value_35 = capture1._value if not capture1._state else capture1.get()
                value_36 = _Cell(value_35)
                value_37 = capture2._value if not capture2._state else capture2.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                value_40 = capture3._value if not capture3._state else capture3.get()
                value_41 = _Cell(value_40)
                value_42 = capture4._value if not capture4._state else capture4.get()
                value_43 = _Cell(value_42)
                value_44 = capture5._value if not capture5._state else capture5.get()
                value_45 = _Cell(value_44)
                return value_31(value_34, value_36, value_39, value_41, value_43, value_45)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_158_c31397684b), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_46 = value_31(value_20, value_22, value_24, value_26, value_28, value_30)
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_46, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_dc0a4ed357 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_dc0a4ed357(state, local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1, local_t2p_l500_93817ce5d7_2, local_t2p_l501_1fb8749e80_3, local_t2p_l502_99e128b1e4_4, local_t2p_l503_ed16e6bea3_5, local_t2p_l504_6040cb87d3_6, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_dc0a4ed357"
    if not _by_value:
        local_t2p_l498_469f77a78e_0 = local_t2p_l498_469f77a78e_0._value if not local_t2p_l498_469f77a78e_0._state else local_t2p_l498_469f77a78e_0.get()
        local_t2p_l499_e1383f4d52_1 = local_t2p_l499_e1383f4d52_1._value if not local_t2p_l499_e1383f4d52_1._state else local_t2p_l499_e1383f4d52_1.get()
        local_t2p_l500_93817ce5d7_2 = local_t2p_l500_93817ce5d7_2._value if not local_t2p_l500_93817ce5d7_2._state else local_t2p_l500_93817ce5d7_2.get()
        local_t2p_l501_1fb8749e80_3 = local_t2p_l501_1fb8749e80_3._value if not local_t2p_l501_1fb8749e80_3._state else local_t2p_l501_1fb8749e80_3.get()
        local_t2p_l502_99e128b1e4_4 = local_t2p_l502_99e128b1e4_4._value if not local_t2p_l502_99e128b1e4_4._state else local_t2p_l502_99e128b1e4_4.get()
        local_t2p_l503_ed16e6bea3_5 = local_t2p_l503_ed16e6bea3_5._value if not local_t2p_l503_ed16e6bea3_5._state else local_t2p_l503_ed16e6bea3_5.get()
        local_t2p_l504_6040cb87d3_6 = local_t2p_l504_6040cb87d3_6._value if not local_t2p_l504_6040cb87d3_6._state else local_t2p_l504_6040cb87d3_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_dc0a4ed357, unit_2f3b6f3333d2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_dc0a4ed357:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_dc0a4ed357 = True
    try:
        value_8 = local_t2p_l504_6040cb87d3_6
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l505_c54c4e8bce_9 = value_9
        value_11 = local_t2p_l505_c54c4e8bce_9
        value_12 = "resolve"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l506_edb8dfdf9f_14 = value_14
        value_16 = local_t2p_l505_c54c4e8bce_9
        value_17 = local_t2p_l506_edb8dfdf9f_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l507_974132fc1e_18 = value_18
        value_20 = local_t2p_l507_974132fc1e_18
        value_21 = local_t2p_l505_c54c4e8bce_9
        value_22 = local_t2p_l506_edb8dfdf9f_14
        value_23 = _Vector([], 0)
        local_t2p_l508_c00033ee7a_23 = _Cell(value_23)
        value_25 = local_t2p_l508_c00033ee7a_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_26, True)
        value_28 = value_27
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_28, True)
        value_30 = local_t2p_l504_6040cb87d3_6
        value_31 = local_t2p_l498_469f77a78e_0
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l499_e1383f4d52_1
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l500_93817ce5d7_2
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l501_1fb8749e80_3
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l502_99e128b1e4_4
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l503_ed16e6bea3_5
        value_42 = _Cell(value_41)
        def value_43(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                value_51 = _Cell(value_50)
                value_52 = capture3._value if not capture3._state else capture3.get()
                value_53 = _Cell(value_52)
                value_54 = capture4._value if not capture4._state else capture4.get()
                value_55 = _Cell(value_54)
                value_56 = capture5._value if not capture5._state else capture5.get()
                value_57 = _Cell(value_56)
                return value_43(value_46, value_48, value_51, value_53, value_55, value_57)
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_158_c0c8abb275), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_58 = value_43(value_32, value_34, value_36, value_38, value_40, value_42)
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_58, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_d5d00d5d65 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_arr_d5d00d5d65(state, local_t2p_l516_ae30b01bc5_0, local_t2p_l517_0d317d136f_1, local_t2p_l518_0660c091ee_2, local_t2p_l519_8cffd8b1b1_3, local_t2p_l520_24a0ed1c81_4, local_t2p_l521_fb7dbd9e24_5, local_t2p_l522_60f1e343f3_6, local_t2p_l523_dc52ff6926_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_arr_d5d00d5d65"
    if not _by_value:
        local_t2p_l516_ae30b01bc5_0 = local_t2p_l516_ae30b01bc5_0._value if not local_t2p_l516_ae30b01bc5_0._state else local_t2p_l516_ae30b01bc5_0.get()
        local_t2p_l517_0d317d136f_1 = local_t2p_l517_0d317d136f_1._value if not local_t2p_l517_0d317d136f_1._state else local_t2p_l517_0d317d136f_1.get()
        local_t2p_l518_0660c091ee_2 = local_t2p_l518_0660c091ee_2._value if not local_t2p_l518_0660c091ee_2._state else local_t2p_l518_0660c091ee_2.get()
        local_t2p_l519_8cffd8b1b1_3 = local_t2p_l519_8cffd8b1b1_3._value if not local_t2p_l519_8cffd8b1b1_3._state else local_t2p_l519_8cffd8b1b1_3.get()
        local_t2p_l520_24a0ed1c81_4 = local_t2p_l520_24a0ed1c81_4._value if not local_t2p_l520_24a0ed1c81_4._state else local_t2p_l520_24a0ed1c81_4.get()
        local_t2p_l521_fb7dbd9e24_5 = local_t2p_l521_fb7dbd9e24_5._value if not local_t2p_l521_fb7dbd9e24_5._state else local_t2p_l521_fb7dbd9e24_5.get()
        local_t2p_l522_60f1e343f3_6 = local_t2p_l522_60f1e343f3_6._value if not local_t2p_l522_60f1e343f3_6._state else local_t2p_l522_60f1e343f3_6.get()
        local_t2p_l523_dc52ff6926_7 = local_t2p_l523_dc52ff6926_7._value if not local_t2p_l523_dc52ff6926_7._state else local_t2p_l523_dc52ff6926_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_d5d00d5d65, unit_514c3ba0a3be, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_d5d00d5d65:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_arr_d5d00d5d65 = True
    try:
        value_9 = local_t2p_l522_60f1e343f3_6
        value_10 = local_t2p_l523_dc52ff6926_7
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_9, value_10, True)
        local_t2p_l524_fe15ee999e_11 = value_11
        value_13 = None
        try:
            try:
                value_15 = local_t2p_l524_fe15ee999e_11
                value_16 = local_t2p_l516_ae30b01bc5_0
                value_17 = _Cell(value_16)
                value_18 = local_t2p_l517_0d317d136f_1
                value_19 = _Cell(value_18)
                value_20 = local_t2p_l518_0660c091ee_2
                value_21 = _Cell(value_20)
                value_22 = local_t2p_l519_8cffd8b1b1_3
                value_23 = _Cell(value_22)
                value_24 = local_t2p_l520_24a0ed1c81_4
                value_25 = _Cell(value_24)
                value_26 = local_t2p_l521_fb7dbd9e24_5
                value_27 = _Cell(value_26)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_e67e6ea2ad(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_29 = capture0._value if not capture0._state else capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1._value if not capture1._state else capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2._value if not capture2._state else capture2.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture3._value if not capture3._state else capture3.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture4._value if not capture4._state else capture4.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture5._value if not capture5._state else capture5.get()
                        value_42 = _Cell(value_41)
                        return value_28(value_31, value_33, value_36, value_38, value_40, value_42)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_e67e6ea2ad, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_158_e67e6ea2ad), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_43 = value_28(value_17, value_19, value_21, value_23, value_25, value_27)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_15, value_43, True)
                raise _Return(value_44)
            except _Thrown as value_14:
                if value_14.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l525_a3d70e171d_44 = _Cell(value_14.value)
                    value_46 = local_t2p_l524_fe15ee999e_11
                    value_47 = local_t2p_l525_a3d70e171d_44._value if not local_t2p_l525_a3d70e171d_44._state else local_t2p_l525_a3d70e171d_44.get()
                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_46, value_47, True)
                    value_49 = local_t2p_l524_fe15ee999e_11
                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_49, True)
                    raise _Return(value_50)
                else:
                    raise
        except BaseException as value_14:
            value_13 = value_14
        if not isinstance(value_13, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_13):
                    pass
            except BaseException as value_14:
                value_13 = value_14
        if value_13 is not None:
            raise value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef(state, local_t2p_l587_ef53ba7415_0, local_t2p_l588_bc059e6636_1, local_t2p_l589_4a5b73129b_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef"
    if not _by_value:
        local_t2p_l587_ef53ba7415_0 = local_t2p_l587_ef53ba7415_0._value if not local_t2p_l587_ef53ba7415_0._state else local_t2p_l587_ef53ba7415_0.get()
        local_t2p_l588_bc059e6636_1 = local_t2p_l588_bc059e6636_1._value if not local_t2p_l588_bc059e6636_1._state else local_t2p_l588_bc059e6636_1.get()
        local_t2p_l589_4a5b73129b_2 = local_t2p_l589_4a5b73129b_2._value if not local_t2p_l589_4a5b73129b_2._state else local_t2p_l589_4a5b73129b_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef, unit_51fda80c043a, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1477_2a73a8f8ef = True
    try:
        value_4 = local_t2p_l587_ef53ba7415_0
        value_5 = local_t2p_l588_bc059e6636_1
        value_6 = local_t2p_l589_4a5b73129b_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_3110b131ac = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_3110b131ac(state, local_t2p_l1011_0b8148a55f_0, local_t2p_l1012_d9641f60b9_1, local_t2p_l1013_78f7c393d1_2, local_t2p_l1014_c613cca9a6_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_3110b131ac"
    if not _by_value:
        local_t2p_l1011_0b8148a55f_0 = local_t2p_l1011_0b8148a55f_0._value if not local_t2p_l1011_0b8148a55f_0._state else local_t2p_l1011_0b8148a55f_0.get()
        local_t2p_l1012_d9641f60b9_1 = local_t2p_l1012_d9641f60b9_1._value if not local_t2p_l1012_d9641f60b9_1._state else local_t2p_l1012_d9641f60b9_1.get()
        local_t2p_l1013_78f7c393d1_2 = local_t2p_l1013_78f7c393d1_2._value if not local_t2p_l1013_78f7c393d1_2._state else local_t2p_l1013_78f7c393d1_2.get()
        local_t2p_l1014_c613cca9a6_3 = local_t2p_l1014_c613cca9a6_3._value if not local_t2p_l1014_c613cca9a6_3._state else local_t2p_l1014_c613cca9a6_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_3110b131ac, unit_46d50e75275d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_3110b131ac:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_3110b131ac = True
    try:
        value_5 = local_t2p_l1014_c613cca9a6_3
        value_6 = local_t2p_l1014_c613cca9a6_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "onFulfilled_21492", value_7, True)
        value_9 = local_t2p_l1014_c613cca9a6_3
        value_10 = local_t2p_l1011_0b8148a55f_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1012_d9641f60b9_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1013_78f7c393d1_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                return value_16(value_18, value_20, value_22)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_214_b8167ff541), (state, capture0, capture1, capture2,))
        value_23 = value_16(value_11, value_13, value_15)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb(state, local_t2p_l1142_1894439895_0, local_t2p_l1143_8eebfb4069_1, local_t2p_l1144_c87b11c899_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb"
    if not _by_value:
        local_t2p_l1142_1894439895_0 = local_t2p_l1142_1894439895_0._value if not local_t2p_l1142_1894439895_0._state else local_t2p_l1142_1894439895_0.get()
        local_t2p_l1143_8eebfb4069_1 = local_t2p_l1143_8eebfb4069_1._value if not local_t2p_l1143_8eebfb4069_1._state else local_t2p_l1143_8eebfb4069_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb, unit_5bbac5f8a3a6
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2194_3c09dfabdb = True
    try:
        value_4 = local_t2p_l1142_1894439895_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1143_8eebfb4069_1
        value_7 = unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_method_21_3295fa3320(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_23916__11129d04c8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_23916__11129d04c8(state, local_t2p_l1239_e2d518f83b_0, local_t2p_l1240_56958605a0_1, local_t2p_l1241_07ee27cf61_2, local_t2p_l1242_d079ed5c2a_3, local_t2p_l1243_5b54c06045_4, local_t2p_l1244_e0127f2446_5, local_t2p_l1245_da2743213b_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_23916__11129d04c8"
    if not _by_value:
        local_t2p_l1240_56958605a0_1 = local_t2p_l1240_56958605a0_1._value if not local_t2p_l1240_56958605a0_1._state else local_t2p_l1240_56958605a0_1.get()
        local_t2p_l1241_07ee27cf61_2 = local_t2p_l1241_07ee27cf61_2._value if not local_t2p_l1241_07ee27cf61_2._state else local_t2p_l1241_07ee27cf61_2.get()
        local_t2p_l1242_d079ed5c2a_3 = local_t2p_l1242_d079ed5c2a_3._value if not local_t2p_l1242_d079ed5c2a_3._state else local_t2p_l1242_d079ed5c2a_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_23916__11129d04c8, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_23916__11129d04c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_23916__11129d04c8 = True
    try:
        value_8 = local_t2p_l1241_07ee27cf61_2
        value_9 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, "INACTIVE", True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l1246_5287da8115_14 = value_14
        value_16 = local_t2p_l1246_5287da8115_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l1242_d079ed5c2a_3
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
            value_21 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
            value_21 = value_21._value if not value_21._state else value_21.get()
            value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_21, "INACTIVE", True)
            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_22, True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_18 = value_25
        else:
            value_26 = local_t2p_l1246_5287da8115_14
            value_18 = value_26
        value_27 = value_18
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_29 = local_t2p_l1240_56958605a0_1
            local_t2p_l1247_0bd84eebd7_29 = value_29
            value_31 = "inertia"
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            local_t2p_l1248_b638bb0326_32 = value_32
            value_34 = local_t2p_l1240_56958605a0_1
            local_t2p_l1249_20ebb28f4c_34 = value_34
            value_36 = local_t2p_l1249_20ebb28f4c_34
            value_37 = "_reload"
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
            local_t2p_l1250_b33f2a40c3_39 = value_39
            value_41 = local_t2p_l1249_20ebb28f4c_34
            value_42 = local_t2p_l1250_b33f2a40c3_39
            value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
            local_t2p_l1251_5e5d7c8318_43 = value_43
            value_45 = local_t2p_l1251_5e5d7c8318_43
            value_46 = local_t2p_l1249_20ebb28f4c_34
            value_47 = local_t2p_l1250_b33f2a40c3_39
            value_48 = _Vector([], 0)
            local_t2p_l1252_ccf57baf2e_48 = _Cell(value_48)
            value_50 = local_t2p_l1252_ccf57baf2e_48
            value_51 = value_50
            value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_51, True)
            value_53 = value_52
            local_t2p_l1253_e44fae6421_53 = value_53
            value_55 = local_t2p_l1247_0bd84eebd7_29
            value_56 = local_t2p_l1248_b638bb0326_32
            value_57 = local_t2p_l1253_e44fae6421_53
            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_55, value_56, value_57, True, True)
            value_59 = local_t2p_l1253_e44fae6421_53
            value_60 = value_59
            value_61 = value_60
            value_62 = 1.0
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
            return value_63
        else:
            value_64 = local_t2p_l1240_56958605a0_1
            local_t2p_l1254_322aa9bc6c_64 = value_64
            value_66 = "inertia"
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
            local_t2p_l1255_7c2e749da2_67 = value_67
            value_69 = local_t2p_l1240_56958605a0_1
            local_t2p_l1256_db7b8302ba_69 = value_69
            value_71 = local_t2p_l1256_db7b8302ba_69
            value_72 = "_unload"
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
            value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_71, value_73, True)
            local_t2p_l1257_e4bec27cc2_74 = value_74
            value_76 = local_t2p_l1256_db7b8302ba_69
            value_77 = local_t2p_l1257_e4bec27cc2_74
            value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_76, value_77, True)
            local_t2p_l1258_ee2b8dadb8_78 = value_78
            value_80 = local_t2p_l1258_ee2b8dadb8_78
            value_81 = local_t2p_l1256_db7b8302ba_69
            value_82 = local_t2p_l1257_e4bec27cc2_74
            value_83 = _Vector([], 0)
            local_t2p_l1259_a8d27df13c_83 = _Cell(value_83)
            value_85 = local_t2p_l1259_a8d27df13c_83
            value_86 = value_85
            value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_80, value_81, value_82, value_86, True)
            value_88 = value_87
            local_t2p_l1260_54ede439a7_88 = value_88
            value_90 = local_t2p_l1254_322aa9bc6c_64
            value_91 = local_t2p_l1255_7c2e749da2_67
            value_92 = local_t2p_l1260_54ede439a7_88
            value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_90, value_91, value_92, True, True)
            value_94 = local_t2p_l1260_54ede439a7_88
            value_95 = value_94
            value_96 = value_95
            value_97 = 5.0
            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_97,))
            return value_98
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_99
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_fiber_ts_t2p_call_2391_9bb641cae0(state, local_t2p_l1261_b8de300dd3_0, local_t2p_l1262_54f2257155_1, local_t2p_l1263_ded13b6c2a_2, local_t2p_l1264_205ab2dc4c_3, local_t2p_l1265_ed8f8ec145_4, local_t2p_l1266_4b898b4f34_5, local_t2p_l1267_d33e6ac9cb_6, local_t2p_l1268_099379b84d_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2391_9bb641cae0"
    if not _by_value:
        local_t2p_l1261_b8de300dd3_0 = local_t2p_l1261_b8de300dd3_0._value if not local_t2p_l1261_b8de300dd3_0._state else local_t2p_l1261_b8de300dd3_0.get()
        local_t2p_l1262_54f2257155_1 = local_t2p_l1262_54f2257155_1._value if not local_t2p_l1262_54f2257155_1._state else local_t2p_l1262_54f2257155_1.get()
        local_t2p_l1263_ded13b6c2a_2 = local_t2p_l1263_ded13b6c2a_2._value if not local_t2p_l1263_ded13b6c2a_2._state else local_t2p_l1263_ded13b6c2a_2.get()
        local_t2p_l1264_205ab2dc4c_3 = local_t2p_l1264_205ab2dc4c_3._value if not local_t2p_l1264_205ab2dc4c_3._state else local_t2p_l1264_205ab2dc4c_3.get()
        local_t2p_l1265_ed8f8ec145_4 = local_t2p_l1265_ed8f8ec145_4._value if not local_t2p_l1265_ed8f8ec145_4._state else local_t2p_l1265_ed8f8ec145_4.get()
        local_t2p_l1266_4b898b4f34_5 = local_t2p_l1266_4b898b4f34_5._value if not local_t2p_l1266_4b898b4f34_5._state else local_t2p_l1266_4b898b4f34_5.get()
        local_t2p_l1268_099379b84d_7 = local_t2p_l1268_099379b84d_7._value if not local_t2p_l1268_099379b84d_7._state else local_t2p_l1268_099379b84d_7.get()
    try:
        value_9 = local_t2p_l1261_b8de300dd3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1262_54f2257155_1
        value_12 = local_t2p_l1263_ded13b6c2a_2
        value_13 = local_t2p_l1264_205ab2dc4c_3
        value_14 = local_t2p_l1268_099379b84d_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1265_ed8f8ec145_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1266_4b898b4f34_5
        value_19 = _Cell(value_18)
        value_20 = fn_vendor_cordis_src_fiber_ts_t2p_fn_23916__11129d04c8(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14(state, local_t2p_l1457_fed9838c88_0, local_t2p_l1458_85e10000f8_1, local_t2p_l1459_5bea5bb229_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14"
    if not _by_value:
        local_t2p_l1457_fed9838c88_0 = local_t2p_l1457_fed9838c88_0._value if not local_t2p_l1457_fed9838c88_0._state else local_t2p_l1457_fed9838c88_0.get()
        local_t2p_l1458_85e10000f8_1 = local_t2p_l1458_85e10000f8_1._value if not local_t2p_l1458_85e10000f8_1._state else local_t2p_l1458_85e10000f8_1.get()
        local_t2p_l1459_5bea5bb229_2 = local_t2p_l1459_5bea5bb229_2._value if not local_t2p_l1459_5bea5bb229_2._state else local_t2p_l1459_5bea5bb229_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_66e944da14 = True
    try:
        value_4 = local_t2p_l1458_85e10000f8_1
        value_5 = local_t2p_l1459_5bea5bb229_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l1460_7bb92ece33_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l1460_7bb92ece33_6
                value_11 = local_t2p_l1457_fed9838c88_0
                value_12 = _Cell(value_11)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_c2a293c10d(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0._value if not capture0._state else capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_c2a293c10d, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_c2a293c10d), (state, capture0,))
                value_16 = value_13(value_12)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_10, value_16, True)
                raise _Return(value_17)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1461_aebc4dd60f_17 = _Cell(value_9.value)
                    value_19 = local_t2p_l1460_7bb92ece33_6
                    value_20 = local_t2p_l1461_aebc4dd60f_17._value if not local_t2p_l1461_aebc4dd60f_17._state else local_t2p_l1461_aebc4dd60f_17.get()
                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_19, value_20, True)
                    value_22 = local_t2p_l1460_7bb92ece33_6
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_22, True)
                    raise _Return(value_23)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55(state, local_t2p_l1649_35b3f8847f_0, local_t2p_l1650_2056037574_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55"
    if not _by_value:
        local_t2p_l1649_35b3f8847f_0 = local_t2p_l1649_35b3f8847f_0._value if not local_t2p_l1649_35b3f8847f_0._state else local_t2p_l1649_35b3f8847f_0.get()
        local_t2p_l1650_2056037574_1 = local_t2p_l1650_2056037574_1._value if not local_t2p_l1650_2056037574_1._state else local_t2p_l1650_2056037574_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55, unit_065c0f55de4e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55 = True
    try:
        value_3 = local_t2p_l1650_2056037574_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l1651_c6cff4643a_4 = value_4
        value_6 = local_t2p_l1651_c6cff4643a_4
        value_7 = "allSettled"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1652_9702237bc9_9 = value_9
        value_11 = local_t2p_l1651_c6cff4643a_4
        value_12 = local_t2p_l1652_9702237bc9_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1653_8a65f493a7_13 = value_13
        value_15 = local_t2p_l1653_8a65f493a7_13
        value_16 = local_t2p_l1651_c6cff4643a_4
        value_17 = local_t2p_l1652_9702237bc9_9
        value_18 = local_t2p_l1650_2056037574_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "execution_26746", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "tasks", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l1654_2f434f69d8_22 = _Cell(value_22)
        value_24 = local_t2p_l1654_2f434f69d8_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_27, True)
        value_29 = local_t2p_l1650_2056037574_1
        value_30 = local_t2p_l1649_35b3f8847f_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323(state, local_t2p_l1735_548abfbf50_0, local_t2p_l1736_d5257b47c1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323"
    if not _by_value:
        local_t2p_l1736_d5257b47c1_1 = local_t2p_l1736_d5257b47c1_1._value if not local_t2p_l1736_d5257b47c1_1._state else local_t2p_l1736_d5257b47c1_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_252c745323 = True
    try:
        value_3 = local_t2p_l1736_d5257b47c1_1
        value_4 = local_t2p_l1736_d5257b47c1_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_a3728f294d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_a3728f294d(state, local_t2p_l1788_4e6c2848ab_0, local_t2p_l1789_cf36b144ac_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_a3728f294d"
    if not _by_value:
        local_t2p_l1788_4e6c2848ab_0 = local_t2p_l1788_4e6c2848ab_0._value if not local_t2p_l1788_4e6c2848ab_0._state else local_t2p_l1788_4e6c2848ab_0.get()
        local_t2p_l1789_cf36b144ac_1 = local_t2p_l1789_cf36b144ac_1._value if not local_t2p_l1789_cf36b144ac_1._state else local_t2p_l1789_cf36b144ac_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_a3728f294d, unit_73e301235121, unit_a28d0c353178, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_a3728f294d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_a3728f294d = True
    try:
        value_3 = local_t2p_l1789_cf36b144ac_1
        value_4 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_4, "FiberError", True)
        value_6 = "DISPOSED"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l1790_450274f35e_9 = _Cell(value_9)
        value_11 = local_t2p_l1790_450274f35e_9
        value_12 = value_11
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_12, True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_13, True)
        value_15 = local_t2p_l1789_cf36b144ac_1
        value_16 = local_t2p_l1788_4e6c2848ab_0
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1):
                return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5(state, capture0, _Cell(argument1))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_288_8c047002f5), (state, capture0,))
        value_21 = value_18(value_17)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9445___e004b76ca5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_9445___e004b76ca5(state, local_t2p_l1915_3f4f0d543f_0, local_t2p_l1916_6e9684e532_1, local_t2p_l1917_77e9bf6a1a_2, local_t2p_l1918_cd59199580_3, local_t2p_l1919_245eb2d1b6_4, local_t2p_l1920_54b69cf605_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_9445___e004b76ca5"
    if not _by_value:
        local_t2p_l1916_6e9684e532_1 = local_t2p_l1916_6e9684e532_1._value if not local_t2p_l1916_6e9684e532_1._state else local_t2p_l1916_6e9684e532_1.get()
        local_t2p_l1920_54b69cf605_5 = local_t2p_l1920_54b69cf605_5._value if not local_t2p_l1920_54b69cf605_5._state else local_t2p_l1920_54b69cf605_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9445___e004b76ca5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9445___e004b76ca5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_9445___e004b76ca5 = True
    try:
        value_7 = local_t2p_l1916_6e9684e532_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "_disposables", True)
        local_t2p_l1921_250bb7ad7b_8 = value_8
        value_10 = local_t2p_l1921_250bb7ad7b_8
        value_11 = "push"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l1922_623a4edd21_13 = value_13
        value_15 = local_t2p_l1921_250bb7ad7b_8
        value_16 = local_t2p_l1922_623a4edd21_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l1923_213ce400fc_17 = value_17
        value_19 = local_t2p_l1923_213ce400fc_17
        value_20 = local_t2p_l1921_250bb7ad7b_8
        value_21 = local_t2p_l1922_623a4edd21_13
        value_22 = local_t2p_l1920_54b69cf605_5
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l1924_9bae484bcf_24 = _Cell(value_24)
        value_26 = local_t2p_l1924_9bae484bcf_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_27, True)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455(state, local_t2p_l2058_19d22b17ee_0, local_t2p_l2059_8a28fed5bd_1, local_t2p_l2060_27627d0809_2, local_t2p_l2061_8bd6a5e5f5_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455"
    if not _by_value:
        local_t2p_l2058_19d22b17ee_0 = local_t2p_l2058_19d22b17ee_0._value if not local_t2p_l2058_19d22b17ee_0._state else local_t2p_l2058_19d22b17ee_0.get()
        local_t2p_l2059_8a28fed5bd_1 = local_t2p_l2059_8a28fed5bd_1._value if not local_t2p_l2059_8a28fed5bd_1._state else local_t2p_l2059_8a28fed5bd_1.get()
        local_t2p_l2060_27627d0809_2 = local_t2p_l2060_27627d0809_2._value if not local_t2p_l2060_27627d0809_2._state else local_t2p_l2060_27627d0809_2.get()
        local_t2p_l2061_8bd6a5e5f5_3 = local_t2p_l2061_8bd6a5e5f5_3._value if not local_t2p_l2061_8bd6a5e5f5_3._state else local_t2p_l2061_8bd6a5e5f5_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455, unit_2f3b6f3333d2, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455 = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_182abf1306(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_182abf1306, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_182abf1306), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_fiber_ts:5023", "emitPluginDisposed", 2.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l2061_8bd6a5e5f5_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "context", True)
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2061_8bd6a5e5f5_3
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_12, value_15], 2)
        local_t2p_l2062_97c7cb64ef_16 = _Cell(value_16)
        value_18 = local_t2p_l2062_97c7cb64ef_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_19, "emitPluginDisposed", True, True)
        value_21 = local_t2p_l2061_8bd6a5e5f5_3
        value_22 = local_t2p_l2058_19d22b17ee_0
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l2059_8a28fed5bd_1
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l2060_27627d0809_2
        value_27 = _Cell(value_26)
        def value_28(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture1._value if not capture1._state else capture1.get()
                value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                value_34 = _Cell(value_33)
                value_35 = capture2._value if not capture2._state else capture2.get()
                value_36 = _Cell(value_35)
                return value_28(value_31, value_34, value_36)
            return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_72addbd03b), (state, capture0, capture1, capture2,))
        value_37 = value_28(value_23, value_25, value_27)
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_37, True)
        return None
    except _Return as returned:
        return returned.value
