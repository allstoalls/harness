# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c = False
def fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
        local_t2p_l73_0c46b7f83c_1 = local_t2p_l73_0c46b7f83c_1._value if not local_t2p_l73_0c46b7f83c_1._state else local_t2p_l73_0c46b7f83c_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c, unit_22183e80031a, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_6253c7a02c = True
    try:
        value_3 = local_t2p_l73_0c46b7f83c_1
        value_4 = local_t2p_l73_0c46b7f83c_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "issues_941", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "length", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l73_0c46b7f83c_1
        value_9 = local_t2p_l72_8a8b358134_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9, invoke, clone, state._function_code(unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3 = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
        local_t2p_l200_41909c15b8_1 = local_t2p_l200_41909c15b8_1._value if not local_t2p_l200_41909c15b8_1._state else local_t2p_l200_41909c15b8_1.get()
        local_t2p_l201_6cec617665_2 = local_t2p_l201_6cec617665_2._value if not local_t2p_l201_6cec617665_2._state else local_t2p_l201_6cec617665_2.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3, unit_22183e80031a, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_b as unit_22183e80031a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_00491d5fc3 = True
    try:
        value_4 = local_t2p_l199_7c77063e68_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l200_41909c15b8_1
        value_7 = local_t2p_l201_6cec617665_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l201_6cec617665_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_22183e80031a.fn_vendor_loader_src_config_group_ts_t2p_me_a5f17213de(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3, local_t2p_l228_6a7fb1bc94_4, local_t2p_l229_5aaa784563_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f"
    if not _by_value:
        local_t2p_l224_cf6aece5de_0 = local_t2p_l224_cf6aece5de_0._value if not local_t2p_l224_cf6aece5de_0._state else local_t2p_l224_cf6aece5de_0.get()
        local_t2p_l225_a8efe57cb0_1 = local_t2p_l225_a8efe57cb0_1._value if not local_t2p_l225_a8efe57cb0_1._state else local_t2p_l225_a8efe57cb0_1.get()
        local_t2p_l226_6c9e9c148d_2 = local_t2p_l226_6c9e9c148d_2._value if not local_t2p_l226_6c9e9c148d_2._state else local_t2p_l226_6c9e9c148d_2.get()
        local_t2p_l227_2d4d13c241_3 = local_t2p_l227_2d4d13c241_3._value if not local_t2p_l227_2d4d13c241_3._state else local_t2p_l227_2d4d13c241_3.get()
        local_t2p_l229_5aaa784563_5 = local_t2p_l229_5aaa784563_5._value if not local_t2p_l229_5aaa784563_5._state else local_t2p_l229_5aaa784563_5.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f, unit_51fda80c043a, unit_a08a743a62ea
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_7 as unit_a08a743a62ea
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_16bdbc192f = True
    try:
        value_7 = local_t2p_l224_cf6aece5de_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l225_a8efe57cb0_1
        value_10 = local_t2p_l229_5aaa784563_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l226_6c9e9c148d_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l227_2d4d13c241_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l229_5aaa784563_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_a08a743a62ea.fn_vendor_loader_src_config_group_ts_t2p_fn_695715ffd1(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6 = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6(state, local_t2p_l414_2e85eb511f_0, local_t2p_l415_301f0c8f2d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6"
    if not _by_value:
        local_t2p_l414_2e85eb511f_0 = local_t2p_l414_2e85eb511f_0._value if not local_t2p_l414_2e85eb511f_0._state else local_t2p_l414_2e85eb511f_0.get()
        local_t2p_l415_301f0c8f2d_1 = local_t2p_l415_301f0c8f2d_1._value if not local_t2p_l415_301f0c8f2d_1._state else local_t2p_l415_301f0c8f2d_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6, unit_a28d0c353178, unit_eb8db7198736
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_d as unit_eb8db7198736
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_f078cab0b6 = True
    try:
        value_3 = local_t2p_l415_301f0c8f2d_1
        value_4 = local_t2p_l415_301f0c8f2d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l414_2e85eb511f_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde, invoke, clone, state._function_code(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ge_911de3fbde), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5 = False
def fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3, local_t2p_l462_8dbc4a143e_4, local_t2p_l463_04970c883d_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5"
    if not _by_value:
        local_t2p_l458_738c2d6f83_0 = local_t2p_l458_738c2d6f83_0._value if not local_t2p_l458_738c2d6f83_0._state else local_t2p_l458_738c2d6f83_0.get()
        local_t2p_l459_f025a8fe43_1 = local_t2p_l459_f025a8fe43_1._value if not local_t2p_l459_f025a8fe43_1._state else local_t2p_l459_f025a8fe43_1.get()
        local_t2p_l460_9b507ad7c4_2 = local_t2p_l460_9b507ad7c4_2._value if not local_t2p_l460_9b507ad7c4_2._state else local_t2p_l460_9b507ad7c4_2.get()
        local_t2p_l461_2459c399db_3 = local_t2p_l461_2459c399db_3._value if not local_t2p_l461_2459c399db_3._state else local_t2p_l461_2459c399db_3.get()
        local_t2p_l462_8dbc4a143e_4 = local_t2p_l462_8dbc4a143e_4._value if not local_t2p_l462_8dbc4a143e_4._state else local_t2p_l462_8dbc4a143e_4.get()
        local_t2p_l463_04970c883d_5 = local_t2p_l463_04970c883d_5._value if not local_t2p_l463_04970c883d_5._state else local_t2p_l463_04970c883d_5.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb8db7198736
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_d as unit_eb8db7198736
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ct_2209d2c6c5 = True
    try:
        value_7 = local_t2p_l460_9b507ad7c4_2
        value_8 = local_t2p_l459_f025a8fe43_1
        value_9 = local_t2p_l461_2459c399db_3
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l461_2459c399db_3
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "fiber", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "entry", True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "parent", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "tree", True)
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_10, value_16], 2)
        local_t2p_l464_06b95a23fa_17 = _Cell(value_17)
        value_19 = local_t2p_l464_06b95a23fa_17
        value_20 = value_19
        value_21 = local_t2p_l463_04970c883d_5
        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, value_7, value_8, value_20, value_21, True)
        value_23 = local_t2p_l459_f025a8fe43_1
        value_24 = local_t2p_l461_2459c399db_3
        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_23, "ctx", value_24, True)
        value_26 = local_t2p_l459_f025a8fe43_1
        value_27 = local_t2p_l462_8dbc4a143e_4
        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_26, "config", value_27, True)
        value_29 = local_t2p_l461_2459c399db_3
        local_t2p_l465_674f3ec0aa_29 = value_29
        value_31 = local_t2p_l465_674f3ec0aa_29
        value_32 = "on"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l466_b2a921a891_34 = value_34
        value_36 = local_t2p_l465_674f3ec0aa_29
        value_37 = local_t2p_l466_b2a921a891_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l467_77efe3b9a4_38 = value_38
        value_40 = local_t2p_l467_77efe3b9a4_38
        value_41 = local_t2p_l465_674f3ec0aa_29
        value_42 = local_t2p_l466_b2a921a891_34
        value_43 = "internal/update"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l458_738c2d6f83_0
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l459_f025a8fe43_1
        value_49 = _Cell(value_48)
        def value_50(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _Cell(value_51)
                value_53 = capture1._value if not capture1._state else capture1.get()
                value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                value_55 = _Cell(value_54)
                return value_50(value_52, value_55)
            return _Function(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15, invoke, clone, state._function_code(unit_eb8db7198736.fn_vendor_loader_src_config_group_ts_t2p_ca_70c4074a15), (state, capture0, capture1,))
        value_56 = value_50(value_47, value_49)
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_56, True)
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_45, value_58], 2)
        local_t2p_l468_2160f67ed6_59 = _Cell(value_59)
        value_61 = local_t2p_l468_2160f67ed6_59
        value_62 = value_61
        value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_62, True)
        value_64 = value_63
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb = False
def fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb"
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb, unit_4851991deb95
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb:
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        _linked_fn_vendor_loader_src_config_group_ts_t2p_mo_27f7428afb = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_group_ts_Group__009f6395d2 = False
def fn_vendor_loader_src_config_group_ts_Group__009f6395d2(state):
    "Generated function: fn_vendor_loader_src_config_group_ts_Group__009f6395d2"
    global _linked_fn_vendor_loader_src_config_group_ts_Group__009f6395d2, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_Group__009f6395d2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_Group__009f6395d2 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Group", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
