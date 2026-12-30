# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9, unit_048cfe28cd6a, unit_a28d0c353178, unit_a3f5c78ce292, unit_db75954e930e
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_8 as unit_048cfe28cd6a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_5 as unit_db75954e930e
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_af5b7eaee9 = True
    try:
        value_3 = local_t2p_l71_410ee583b3_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l71_410ee583b3_1
            value_7 = local_t2p_l70_df915044d4_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a, invoke, clone, state._function_code(unit_048cfe28cd6a.fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l71_410ee583b3_1
            value_15 = local_t2p_l70_df915044d4_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_as_f571d7df82(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_as_f571d7df82, invoke, clone, state._function_code(unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_as_f571d7df82), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_c67b5dfa5c = False
def fn_vendor_loader_src_config_group_ts_t2p_as_c67b5dfa5c(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_c67b5dfa5c"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
        local_t2p_l77_93acd82ba8_1 = local_t2p_l77_93acd82ba8_1._value if not local_t2p_l77_93acd82ba8_1._state else local_t2p_l77_93acd82ba8_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_c67b5dfa5c, unit_02e8c38ac988, unit_259fa5880ff7, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_c67b5dfa5c:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_c67b5dfa5c = True
    try:
        value_3 = local_t2p_l77_93acd82ba8_1
        value_4 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "validateOptions", "validateOptions", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l77_93acd82ba8_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "options_894", True)
        value_9 = _Cell(value_8)
        value_10 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, "EntryTree", "EntryTree", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "sep", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_9, value_13], 2)
        local_t2p_l78_74f2c69a00_14 = _Cell(value_14)
        value_16 = local_t2p_l78_74f2c69a00_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_17, "validateOptions", True, True)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_18, True)
        value_20 = local_t2p_l77_93acd82ba8_1
        value_21 = local_t2p_l76_7abea40ec6_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1):
                return unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073(state, capture0, _Cell(argument1))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073, invoke, clone, state._function_code(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_956e0ac073), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_a46eb4b9d3 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_a46eb4b9d3(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_a46eb4b9d3"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
        local_t2p_l82_620cd159b2_1 = local_t2p_l82_620cd159b2_1._value if not local_t2p_l82_620cd159b2_1._state else local_t2p_l82_620cd159b2_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_a46eb4b9d3, unit_201ee838ff6f, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_a46eb4b9d3:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_a46eb4b9d3 = True
    try:
        value_3 = local_t2p_l82_620cd159b2_1
        value_4 = local_t2p_l82_620cd159b2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "options_894", value_5, True)
        value_7 = local_t2p_l82_620cd159b2_1
        value_8 = local_t2p_l81_ac80d6242e_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_as_6355f06592(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_as_6355f06592, invoke, clone, state._function_code(unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_as_6355f06592), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_8e093ebb82 = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_8e093ebb82(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, local_t2p_l128_3a025aedb1_3, local_t2p_l129_56603719a4_4, local_t2p_l130_57da4bd172_5, local_t2p_l131_8161343142_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_8e093ebb82"
    if not _by_value:
        local_t2p_l125_dfc203f750_0 = local_t2p_l125_dfc203f750_0._value if not local_t2p_l125_dfc203f750_0._state else local_t2p_l125_dfc203f750_0.get()
        local_t2p_l126_a538c967b7_1 = local_t2p_l126_a538c967b7_1._value if not local_t2p_l126_a538c967b7_1._state else local_t2p_l126_a538c967b7_1.get()
        local_t2p_l127_ca7e0756c7_2 = local_t2p_l127_ca7e0756c7_2._value if not local_t2p_l127_ca7e0756c7_2._state else local_t2p_l127_ca7e0756c7_2.get()
        local_t2p_l128_3a025aedb1_3 = local_t2p_l128_3a025aedb1_3._value if not local_t2p_l128_3a025aedb1_3._state else local_t2p_l128_3a025aedb1_3.get()
        local_t2p_l129_56603719a4_4 = local_t2p_l129_56603719a4_4._value if not local_t2p_l129_56603719a4_4._state else local_t2p_l129_56603719a4_4.get()
        local_t2p_l131_8161343142_6 = local_t2p_l131_8161343142_6._value if not local_t2p_l131_8161343142_6._state else local_t2p_l131_8161343142_6.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_8e093ebb82, unit_201ee838ff6f, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_8e093ebb82:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_8e093ebb82 = True
    try:
        value_8 = local_t2p_l125_dfc203f750_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l126_a538c967b7_1
        value_11 = local_t2p_l127_ca7e0756c7_2
        value_12 = local_t2p_l131_8161343142_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l128_3a025aedb1_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l129_56603719a4_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l131_8161343142_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_fn_4f86e784e9(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d = False
def fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
        local_t2p_l160_dba3228c45_1 = local_t2p_l160_dba3228c45_1._value if not local_t2p_l160_dba3228c45_1._state else local_t2p_l160_dba3228c45_1.get()
        local_t2p_l161_56399994a4_2 = local_t2p_l161_56399994a4_2._value if not local_t2p_l161_56399994a4_2._state else local_t2p_l161_56399994a4_2.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d, unit_201ee838ff6f, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_a as unit_201ee838ff6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ca_3c112bd86d = True
    try:
        value_4 = local_t2p_l159_6525af1b89_0
        value_5 = local_t2p_l160_dba3228c45_1
        value_6 = local_t2p_l161_56399994a4_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l161_56399994a4_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = unit_201ee838ff6f.fn_vendor_loader_src_config_group_ts_t2p_me_4da6cf9bcd(state, value_4, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_me_a5f17213de = False
def fn_vendor_loader_src_config_group_ts_t2p_me_a5f17213de(state, local_t2p_l178_3fae759af4_0, local_t2p_l179_3f91bb9e57_1, local_t2p_l180_1b5db7117d_2, local_t2p_l181_d33c509333_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_me_a5f17213de"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_1 = local_t2p_l179_3f91bb9e57_1._value if not local_t2p_l179_3f91bb9e57_1._state else local_t2p_l179_3f91bb9e57_1.get()
        local_t2p_l180_1b5db7117d_2 = local_t2p_l180_1b5db7117d_2._value if not local_t2p_l180_1b5db7117d_2._state else local_t2p_l180_1b5db7117d_2.get()
        local_t2p_l181_d33c509333_3 = local_t2p_l181_d33c509333_3._value if not local_t2p_l181_d33c509333_3._state else local_t2p_l181_d33c509333_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_me_a5f17213de, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_me_a5f17213de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_group_ts_t2p_me_a5f17213de = True
    try:
        value_5 = local_t2p_l181_d33c509333_3
        local_t2p_l182_cadb927072_5 = value_5
        value_7 = local_t2p_l182_cadb927072_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = False
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
            value_10 = value_12
        else:
            value_13 = local_t2p_l182_cadb927072_5
            value_10 = value_13
        value_14 = value_10
        local_t2p_l183_c8ce4b4dfb_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l184_b59a86a168_16 = value_16
        value_18 = local_t2p_l184_b59a86a168_16
        value_19 = local_t2p_l179_3f91bb9e57_1
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "tree", True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "store", True)
        value_22 = local_t2p_l180_1b5db7117d_2
        value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_21, value_22, True)
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_23, True)
        value_25 = local_t2p_l184_b59a86a168_16
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        value_28 = not (value_27)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        local_t2p_l185_cf50a3ed13_30 = value_30
        value_32 = local_t2p_l185_cf50a3ed13_30
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_35 = local_t2p_l185_cf50a3ed13_30
            value_34 = value_35
        else:
            value_36 = local_t2p_l184_b59a86a168_16
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "parent", True)
            value_39 = local_t2p_l179_3f91bb9e57_1
            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_38, value_39, True)
            value_41 = not (value_40)
            value_42 = value_41
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
            value_34 = value_43
        value_44 = value_34
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
        if value_45:
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_46
        else:
            pass
        value_47 = local_t2p_l179_3f91bb9e57_1
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "tree", True)
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "store", True)
        value_50 = local_t2p_l180_1b5db7117d_2
        value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_49, value_50, True, True)
        value_52 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
        value_54 = local_t2p_l184_b59a86a168_16
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "fiber", True)
        local_t2p_l186_9ff616a9ae_56 = value_56
        value_58 = local_t2p_l186_9ff616a9ae_56
        value_59 = value_58.tag
        value_60 = value_59 == 0
        value_61 = value_60
        if not value_60:
            value_62 = local_t2p_l186_9ff616a9ae_56
            value_63 = value_62.tag
            value_64 = value_63 == 1
            value_61 = value_64
        if value_61:
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_65 = value_66
        else:
            value_67 = local_t2p_l186_9ff616a9ae_56
            local_t2p_l187_a8ac76b31e_67 = value_67
            value_69 = local_t2p_l187_a8ac76b31e_67
            value_70 = "dispose"
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
            value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_69, value_71, True)
            local_t2p_l188_42f5e9db0d_72 = value_72
            value_74 = local_t2p_l187_a8ac76b31e_67
            value_75 = local_t2p_l188_42f5e9db0d_72
            value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_74, value_75, True)
            local_t2p_l189_8a5c294126_76 = value_76
            value_78 = local_t2p_l189_8a5c294126_76
            value_79 = local_t2p_l187_a8ac76b31e_67
            value_80 = local_t2p_l188_42f5e9db0d_72
            value_81 = _Vector([], 0)
            local_t2p_l190_f685e4f0ec_81 = _Cell(value_81)
            value_83 = local_t2p_l190_f685e4f0ec_81
            value_84 = value_83
            value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_78, value_79, value_80, value_84, True)
            value_86 = value_85
            value_65 = value_86
        value_87 = value_65
        value_88 = local_t2p_l183_c8ce4b4dfb_14
        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
        value_90 = not (value_89)
        value_91 = value_90
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_92, True)
        if value_93:
            value_94 = local_t2p_l179_3f91bb9e57_1
            local_t2p_l191_cb775d94fb_94 = value_94
            value_96 = local_t2p_l191_cb775d94fb_94
            value_97 = "unlink"
            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
            value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_96, value_98, True)
            local_t2p_l192_b4c235048b_99 = value_99
            value_101 = local_t2p_l191_cb775d94fb_94
            value_102 = local_t2p_l192_b4c235048b_99
            value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_101, value_102, True)
            local_t2p_l193_447a231ebb_103 = value_103
            value_105 = local_t2p_l193_447a231ebb_103
            value_106 = local_t2p_l191_cb775d94fb_94
            value_107 = local_t2p_l192_b4c235048b_99
            value_108 = local_t2p_l184_b59a86a168_16
            value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
            value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "options", True)
            value_111 = _Cell(value_110)
            value_112 = _Vector([value_111], 1)
            local_t2p_l194_cfeac37c04_112 = _Cell(value_112)
            value_114 = local_t2p_l194_cfeac37c04_112
            value_115 = value_114
            value_116 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_105, value_106, value_107, value_115, True)
            value_117 = value_116
        else:
            pass
        value_118 = local_t2p_l179_3f91bb9e57_1
        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, "context", True)
        local_t2p_l195_c327a541d6_119 = value_119
        value_121 = local_t2p_l195_c327a541d6_119
        value_122 = "emit"
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
        value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_121, value_123, True)
        local_t2p_l196_c7afb23433_124 = value_124
        value_126 = local_t2p_l195_c327a541d6_119
        value_127 = local_t2p_l196_c7afb23433_124
        value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_126, value_127, True)
        local_t2p_l197_205f8a75d2_128 = value_128
        value_130 = local_t2p_l197_205f8a75d2_128
        value_131 = local_t2p_l195_c327a541d6_119
        value_132 = local_t2p_l196_c7afb23433_124
        value_133 = "loader/partial-dispose"
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
        value_135 = _Cell(value_134)
        value_136 = local_t2p_l184_b59a86a168_16
        value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136, True)
        value_138 = _Cell(value_137)
        value_139 = local_t2p_l184_b59a86a168_16
        value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, "options", True)
        value_142 = _Cell(value_141)
        value_143 = False
        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_143,))
        value_145 = _Cell(value_144)
        value_146 = _Vector([value_135, value_138, value_142, value_145], 4)
        local_t2p_l198_da5bf2b888_146 = _Cell(value_146)
        value_148 = local_t2p_l198_da5bf2b888_146
        value_149 = value_148
        value_150 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_130, value_131, value_132, value_149, True)
        value_151 = value_150
        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_152
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_32f7ce905e = False
def fn_vendor_loader_src_config_group_ts_t2p_as_32f7ce905e(state, local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_32f7ce905e"
    if not _by_value:
        local_t2p_l242_b6edf2537f_0 = local_t2p_l242_b6edf2537f_0._value if not local_t2p_l242_b6edf2537f_0._state else local_t2p_l242_b6edf2537f_0.get()
        local_t2p_l243_ca8ea9adc4_1 = local_t2p_l243_ca8ea9adc4_1._value if not local_t2p_l243_ca8ea9adc4_1._state else local_t2p_l243_ca8ea9adc4_1.get()
        local_t2p_l244_a1c0e986e2_2 = local_t2p_l244_a1c0e986e2_2._value if not local_t2p_l244_a1c0e986e2_2._state else local_t2p_l244_a1c0e986e2_2.get()
        local_t2p_l245_2dbae27358_3 = local_t2p_l245_2dbae27358_3._value if not local_t2p_l245_2dbae27358_3._state else local_t2p_l245_2dbae27358_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_32f7ce905e, unit_939499ec50a1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_32f7ce905e:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_6 as unit_939499ec50a1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_32f7ce905e = True
    try:
        value_5 = local_t2p_l245_2dbae27358_3
        value_6 = local_t2p_l242_b6edf2537f_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l243_ca8ea9adc4_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l244_a1c0e986e2_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_as_2cc82997c4(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_as_2cc82997c4, invoke, clone, state._function_code(unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_as_2cc82997c4), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_11ba5fdb41 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_11ba5fdb41(state, local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1, local_t2p_l268_7121389634_2, local_t2p_l269_2fffba3d24_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_11ba5fdb41"
    if not _by_value:
        local_t2p_l266_fee92970db_0 = local_t2p_l266_fee92970db_0._value if not local_t2p_l266_fee92970db_0._state else local_t2p_l266_fee92970db_0.get()
        local_t2p_l267_652bd99482_1 = local_t2p_l267_652bd99482_1._value if not local_t2p_l267_652bd99482_1._state else local_t2p_l267_652bd99482_1.get()
        local_t2p_l268_7121389634_2 = local_t2p_l268_7121389634_2._value if not local_t2p_l268_7121389634_2._state else local_t2p_l268_7121389634_2.get()
        local_t2p_l269_2fffba3d24_3 = local_t2p_l269_2fffba3d24_3._value if not local_t2p_l269_2fffba3d24_3._state else local_t2p_l269_2fffba3d24_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_11ba5fdb41, unit_a28d0c353178, unit_a653669a8ed1
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_11ba5fdb41:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_9 as unit_a653669a8ed1
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_11ba5fdb41 = True
    try:
        value_5 = local_t2p_l269_2fffba3d24_3
        value_6 = local_t2p_l266_fee92970db_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l267_652bd99482_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l268_7121389634_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_as_93b5f6d105(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_as_93b5f6d105, invoke, clone, state._function_code(unit_a653669a8ed1.fn_vendor_loader_src_config_group_ts_t2p_as_93b5f6d105), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1(state, local_t2p_l330_a7a556d2e6_0, local_t2p_l331_04a0b96ad3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1"
    if not _by_value:
        local_t2p_l330_a7a556d2e6_0 = local_t2p_l330_a7a556d2e6_0._value if not local_t2p_l330_a7a556d2e6_0._state else local_t2p_l330_a7a556d2e6_0.get()
        local_t2p_l331_04a0b96ad3_1 = local_t2p_l331_04a0b96ad3_1._value if not local_t2p_l331_04a0b96ad3_1._state else local_t2p_l331_04a0b96ad3_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1, unit_939499ec50a1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_6 as unit_939499ec50a1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_823d58feb1 = True
    try:
        value_3 = local_t2p_l331_04a0b96ad3_1
        value_4 = local_t2p_l331_04a0b96ad3_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "oldMap_3293", value_5, True)
        value_7 = local_t2p_l331_04a0b96ad3_1
        value_8 = local_t2p_l330_a7a556d2e6_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_as_435158b54f(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_as_435158b54f, invoke, clone, state._function_code(unit_939499ec50a1.fn_vendor_loader_src_config_group_ts_t2p_as_435158b54f), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_4e6fb8b761 = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_4e6fb8b761(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_4e6fb8b761"
    if not _by_value:
        local_t2p_l406_d8306e591d_0 = local_t2p_l406_d8306e591d_0._value if not local_t2p_l406_d8306e591d_0._state else local_t2p_l406_d8306e591d_0.get()
        local_t2p_l407_abe4c55afc_1 = local_t2p_l407_abe4c55afc_1._value if not local_t2p_l407_abe4c55afc_1._state else local_t2p_l407_abe4c55afc_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_4e6fb8b761, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_af0c78dd9a56, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_4e6fb8b761:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_e as unit_af0c78dd9a56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_4e6fb8b761 = True
    try:
        value_3 = local_t2p_l407_abe4c55afc_1
        value_4 = local_t2p_l407_abe4c55afc_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l408_0278637f05_5 = value_5
        value_7 = local_t2p_l408_0278637f05_5
        value_8 = "update"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l409_9f61996219_10 = value_10
        value_12 = local_t2p_l408_0278637f05_5
        value_13 = local_t2p_l409_9f61996219_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l410_988862de5b_14 = value_14
        value_16 = local_t2p_l410_988862de5b_14
        value_17 = local_t2p_l408_0278637f05_5
        value_18 = local_t2p_l409_9f61996219_10
        value_19 = local_t2p_l407_abe4c55afc_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "config", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l411_d1da75cbbd_23 = _Cell(value_23)
        value_25 = local_t2p_l411_d1da75cbbd_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_26, True)
        value_28 = value_27
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_28, True)
        value_30 = local_t2p_l407_abe4c55afc_1
        value_31 = local_t2p_l406_d8306e591d_0
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1):
                return unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_ge_52cf948a44(state, capture0, _Cell(argument1))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                return value_33(value_35)
            return _Function(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_ge_52cf948a44, invoke, clone, state._function_code(unit_af0c78dd9a56.fn_vendor_loader_src_config_group_ts_t2p_ge_52cf948a44), (state, capture0,))
        value_36 = value_33(value_32)
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_36, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_ge_eba7ca2e03 = False
def fn_vendor_loader_src_config_group_ts_t2p_ge_eba7ca2e03(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_ge_eba7ca2e03"
    if not _by_value:
        local_t2p_l435_db9aa165d2_0 = local_t2p_l435_db9aa165d2_0._value if not local_t2p_l435_db9aa165d2_0._state else local_t2p_l435_db9aa165d2_0.get()
        local_t2p_l436_f9299e6a57_1 = local_t2p_l436_f9299e6a57_1._value if not local_t2p_l436_f9299e6a57_1._state else local_t2p_l436_f9299e6a57_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_eba7ca2e03, unit_259fa5880ff7, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_eba7ca2e03:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_ge_eba7ca2e03 = True
    try:
        value_3 = local_t2p_l436_f9299e6a57_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = local_t2p_l435_db9aa165d2_0
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1):
                return unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7(state, capture0, _Cell(argument1))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _Cell(value_8)
                return value_7(value_9)
            return _Function(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7, invoke, clone, state._function_code(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_ge_833701bfc7), (state, capture0,))
        value_10 = value_7(value_6)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_3, value_4, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_fn_6d488a6eaf = False
def fn_vendor_loader_src_config_group_ts_t2p_fn_6d488a6eaf(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, local_t2p_l445_8af2c7bced_3, local_t2p_l446_a340583acc_4, local_t2p_l447_55e12650b7_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_fn_6d488a6eaf"
    if not _by_value:
        local_t2p_l443_7cdff1acde_1 = local_t2p_l443_7cdff1acde_1._value if not local_t2p_l443_7cdff1acde_1._state else local_t2p_l443_7cdff1acde_1.get()
        local_t2p_l447_55e12650b7_5 = local_t2p_l447_55e12650b7_5._value if not local_t2p_l447_55e12650b7_5._state else local_t2p_l447_55e12650b7_5.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_6d488a6eaf, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_6d488a6eaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_fn_6d488a6eaf = True
    try:
        value_7 = local_t2p_l443_7cdff1acde_1
        local_t2p_l448_5962b1b3fa_7 = value_7
        value_9 = local_t2p_l448_5962b1b3fa_7
        value_10 = "update"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l449_a4336b834a_12 = value_12
        value_14 = local_t2p_l448_5962b1b3fa_7
        value_15 = local_t2p_l449_a4336b834a_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l450_ac16e4845a_16 = value_16
        value_18 = local_t2p_l450_ac16e4845a_16
        value_19 = local_t2p_l448_5962b1b3fa_7
        value_20 = local_t2p_l449_a4336b834a_12
        value_21 = local_t2p_l447_55e12650b7_5
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l451_be64301109_23 = _Cell(value_23)
        value_25 = local_t2p_l451_be64301109_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        return value_28
        return None
    except _Return as returned:
        return returned.value
