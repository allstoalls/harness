# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4232a743a = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4232a743a(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4232a743a"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4232a743a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4232a743a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4232a743a = True
    try:
        value_5 = local_t2p_l4_683efe3e44_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        local_t2p_l5_b0cb50bf84_10 = value_10
        value_12 = local_t2p_l5_b0cb50bf84_10
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = local_t2p_l4_683efe3e44_3
            value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_15, True)
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_19 = "object"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_20, True)
            value_22 = value_21
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
            value_14 = value_23
        else:
            value_24 = local_t2p_l5_b0cb50bf84_10
            value_14 = value_24
        value_25 = value_14
        return value_25
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab04e04d88 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab04e04d88(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, local_t2p_l109_9cb708f1bd_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab04e04d88"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_3 = local_t2p_l108_d9cd7b3475_3._value if not local_t2p_l108_d9cd7b3475_3._state else local_t2p_l108_d9cd7b3475_3.get()
        local_t2p_l109_9cb708f1bd_4 = local_t2p_l109_9cb708f1bd_4._value if not local_t2p_l109_9cb708f1bd_4._state else local_t2p_l109_9cb708f1bd_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab04e04d88, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8b34cb6ffd73, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab04e04d88:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab04e04d88 = True
    try:
        value_6 = local_t2p_l109_9cb708f1bd_4
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c90c5a8e6d
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, "ASSUMED", True)
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = not (value_9)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_5331ee6b05
            value_14 = value_14._value if not value_14._state else value_14.get()
            value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_14, "recursive", True)
            local_t2p_l110_ea352cdc7a_15 = value_15
            value_17 = local_t2p_l110_ea352cdc7a_15
            value_18 = "set"
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
            local_t2p_l111_90fcc95819_20 = value_20
            value_22 = local_t2p_l110_ea352cdc7a_15
            value_23 = local_t2p_l111_90fcc95819_20
            value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
            local_t2p_l112_d2555c70f0_24 = value_24
            value_26 = local_t2p_l112_d2555c70f0_24
            value_27 = local_t2p_l110_ea352cdc7a_15
            value_28 = local_t2p_l111_90fcc95819_20
            value_29 = local_t2p_l108_d9cd7b3475_3
            value_30 = _Cell(value_29)
            value_31 = local_t2p_l109_9cb708f1bd_4
            value_32 = state.global____npm_cache_packages_e149b34141797f1bdf_7c7ebd1d91
            value_32 = value_32._value if not value_32._state else value_32.get()
            value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_32, "PROVEN", True)
            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_31, value_33, True)
            value_35 = value_34
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
            value_37 = _Cell(value_36)
            value_38 = _Vector([value_30, value_37], 2)
            local_t2p_l113_2af19f2002_38 = _Cell(value_38)
            value_40 = local_t2p_l113_2af19f2002_38
            value_41 = value_40
            value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_41, True)
            value_43 = value_42
        else:
            pass
        value_44 = local_t2p_l109_9cb708f1bd_4
        return value_44
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_45
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24(state, local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2, local_t2p_l351_b2d5fd1391_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24"
    if not _by_value:
        local_t2p_l348_5ae7dcd2e8_0 = local_t2p_l348_5ae7dcd2e8_0._value if not local_t2p_l348_5ae7dcd2e8_0._state else local_t2p_l348_5ae7dcd2e8_0.get()
        local_t2p_l349_5e2d6d5316_1 = local_t2p_l349_5e2d6d5316_1._value if not local_t2p_l349_5e2d6d5316_1._state else local_t2p_l349_5e2d6d5316_1.get()
        local_t2p_l351_b2d5fd1391_3 = local_t2p_l351_b2d5fd1391_3._value if not local_t2p_l351_b2d5fd1391_3._state else local_t2p_l351_b2d5fd1391_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24, unit_0d95b9352a6d, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_2 as unit_0d95b9352a6d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24 = True
    try:
        value_5 = local_t2p_l349_5e2d6d5316_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l351_b2d5fd1391_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l348_5ae7dcd2e8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l351_b2d5fd1391_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_a5e16ff36c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_082ee1653b = False
def fn____npm_cache_packages_e149b34141797f1bdf_082ee1653b(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_082ee1653b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_082ee1653b, unit_2b68c174cbd6, unit_5f1acd6a945c, unit_8b34cb6ffd73, unit_bfcd2cd998a0, unit_dd267c808d1e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_082ee1653b:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_f as unit_bfcd2cd998a0
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_e as unit_dd267c808d1e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_082ee1653b = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_63e8303f53(state)
            def clone():
                return value_2()
            return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_63e8303f53, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_63e8303f53), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_bfcd2cd998a0.fn____npm_cache_packages_e149b34141797f1bdf_dcba08dbd0(state)
            def clone():
                return value_4()
            return _Function(unit_bfcd2cd998a0.fn____npm_cache_packages_e149b34141797f1bdf_dcba08dbd0, invoke, clone, state._function_code(unit_bfcd2cd998a0.fn____npm_cache_packages_e149b34141797f1bdf_dcba08dbd0), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3(state)
            def clone():
                return value_8()
            return _Function(unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3, invoke, clone, state._function_code(unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_846be35229(state)
            def clone():
                return value_10()
            return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_846be35229, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_846be35229), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_58b5c976cd = False
def fn____npm_cache_packages_e149b34141797f1bdf_58b5c976cd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_58b5c976cd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_58b5c976cd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_58b5c976cd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_58b5c976cd = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "recursive", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_585575c9c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_585575c9c7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_585575c9c7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_585575c9c7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_585575c9c7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_585575c9c7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "open", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42e262be23 = False
def fn____npm_cache_packages_e149b34141797f1bdf_42e262be23(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42e262be23"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42e262be23, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42e262be23:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42e262be23 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
