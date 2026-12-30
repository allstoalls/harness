# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_d593d51063 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d593d51063(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d593d51063"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d593d51063, unit_176a4f69985d, unit_232313f05355, unit_7b3fe7ddb961, unit_8b118f05f99e, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d593d51063:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d593d51063 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "storage", True, True)
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "persistStorage", False, True)
        local_t2p_l7_cf2c831fd4_8 = value_8
        value_10 = local_t2p_l6_67104717c4_6
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_11, True)
        value_13 = None
        try:
            try:
                value_15 = local_t2p_l4_683efe3e44_3
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_17():
                    nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                    value_18 = _Vector([], 0)
                    local_t2p_l8_73d7c64049_18 = _Cell(value_18)
                    value_20 = local_t2p_l8_73d7c64049_18
                    value_21 = value_20
                    return value_21
                value_22 = value_17()
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_22, "getStorage", True, True)
                local_t2p_l9_48b1474cb7_23 = value_23
                value_25 = local_t2p_l6_67104717c4_6
                value_26 = local_t2p_l9_48b1474cb7_23
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_25, value_26, True)
                value_28 = local_t2p_l9_48b1474cb7_23
                value_29 = value_28
                value_30 = value_29
            except _Thrown as value_14:
                if value_14.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l10_bfb1783f2d_30 = _Cell(value_14.value)
                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    raise _Return(value_32)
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
        value_33 = local_t2p_l7_cf2c831fd4_8
        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l11_3de17e38ad_34 = value_34
        value_36 = local_t2p_l11_3de17e38ad_34
        value_37 = local_t2p_l5_b0cb50bf84_4
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l6_67104717c4_6
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                value_44 = _Cell(value_43)
                value_45 = capture1._value if not capture1._state else capture1.get()
                value_46 = _Cell(value_45)
                return value_41(value_44, value_46)
            return _Function(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026, invoke, clone, state._function_code(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026), (state, capture0, capture1,))
        value_47 = value_41(value_38, value_40)
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getItem", 1.0, "", False, True, value_47, True)
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "getItem", value_48, True)
        value_50 = local_t2p_l11_3de17e38ad_34
        value_51 = local_t2p_l5_b0cb50bf84_4
        value_52 = _Cell(value_51)
        value_53 = local_t2p_l6_67104717c4_6
        value_54 = _Cell(value_53)
        def value_55(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                value_58 = _Cell(value_57)
                value_59 = capture1._value if not capture1._state else capture1.get()
                value_60 = _Cell(value_59)
                return value_55(value_58, value_60)
            return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d), (state, capture0, capture1,))
        value_61 = value_55(value_52, value_54)
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "setItem", 2.0, "", False, True, value_61, True)
        value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, "setItem", value_62, True)
        value_64 = local_t2p_l11_3de17e38ad_34
        value_65 = local_t2p_l6_67104717c4_6
        value_66 = _Cell(value_65)
        def value_67(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_17501f1763(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _Cell(value_68)
                return value_67(value_69)
            return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_17501f1763, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_17501f1763), (state, capture0,))
        value_70 = value_67(value_66)
        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "removeItem", 1.0, "", False, True, value_70, True)
        value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_64, "removeItem", value_71, True)
        value_73 = local_t2p_l11_3de17e38ad_34
        value_74 = value_73
        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_74, True)
        value_76 = local_t2p_l7_cf2c831fd4_8
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
        raise _Return(value_77)
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_78)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
        local_t2p_l46_1d7e83e9bb_4 = local_t2p_l46_1d7e83e9bb_4._value if not local_t2p_l46_1d7e83e9bb_4._state else local_t2p_l46_1d7e83e9bb_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1 = True
    try:
        value_6 = local_t2p_l42_cf6373f4d7_0
        local_t2p_l47_e24738c294_6 = value_6
        value_8 = local_t2p_l47_e24738c294_6
        value_9 = "dispatch"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l48_6e13c3f6c3_11 = value_11
        value_13 = local_t2p_l47_e24738c294_6
        value_14 = local_t2p_l48_6e13c3f6c3_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l49_dfa465f779_15 = value_15
        value_17 = local_t2p_l49_dfa465f779_15
        value_18 = local_t2p_l47_e24738c294_6
        value_19 = local_t2p_l48_6e13c3f6c3_11
        value_20 = _Vector([], 0)
        local_t2p_l50_a93244f920_20 = _Cell(value_20)
        value_22 = local_t2p_l50_a93244f920_20
        value_23 = local_t2p_l46_1d7e83e9bb_4
        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_22, value_23, True)
        value_25 = local_t2p_l50_a93244f920_20
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b = False
def fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
        local_t2p_l83_8862fa430a_1 = local_t2p_l83_8862fa430a_1._value if not local_t2p_l83_8862fa430a_1._state else local_t2p_l83_8862fa430a_1.get()
        local_t2p_l85_d19e62c43f_3 = local_t2p_l85_d19e62c43f_3._value if not local_t2p_l85_d19e62c43f_3._state else local_t2p_l85_d19e62c43f_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b, unit_51fda80c043a, unit_66cd12e18018
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b = True
    try:
        value_5 = local_t2p_l85_d19e62c43f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l82_620cd159b2_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l83_8862fa430a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l85_d19e62c43f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l85_d19e62c43f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_055019fb4a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14 = False
def fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2, local_t2p_l264_f5e4a8caf5_3, local_t2p_l265_b22032509d_4, local_t2p_l266_fee92970db_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14"
    if not _by_value:
        local_t2p_l261_2cf8e99793_0 = local_t2p_l261_2cf8e99793_0._value if not local_t2p_l261_2cf8e99793_0._state else local_t2p_l261_2cf8e99793_0.get()
        local_t2p_l262_1a84a42345_1 = local_t2p_l262_1a84a42345_1._value if not local_t2p_l262_1a84a42345_1._state else local_t2p_l262_1a84a42345_1.get()
        local_t2p_l266_fee92970db_5 = local_t2p_l266_fee92970db_5._value if not local_t2p_l266_fee92970db_5._state else local_t2p_l266_fee92970db_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_d8d0bbb06088, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14 = True
    try:
        value_7 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_7, "node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "env", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_12 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
            value_12 = value_12._value if not value_12._state else value_12.get()
            value_13 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_12, "node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs", True)
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "env", True)
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "MODE", True)
            value_11 = value_15
        else:
            value_16 = 0.0
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = value_18
            value_11 = value_19
        value_20 = "production"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_21, True)
        value_23 = not (value_22)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        local_t2p_l267_652bd99482_25 = _Cell(value_25)
        while True:
            value_27 = True
            if not value_27:
                break
            try:
                value_28 = local_t2p_l267_652bd99482_25._value if not local_t2p_l267_652bd99482_25._state else local_t2p_l267_652bd99482_25.get()
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
                if value_29:
                    value_30 = local_t2p_l266_fee92970db_5
                    value_31 = 0.0
                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
                    value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_30, value_32, True)
                    value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "type", True)
                    value_35 = "__setState"
                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                    value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_36, True)
                    value_38 = value_37
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                    local_t2p_l267_652bd99482_25._value = value_39
                    local_t2p_l267_652bd99482_25._state = 0
                else:
                    raise _Break()
                value_40 = local_t2p_l267_652bd99482_25._value if not local_t2p_l267_652bd99482_25._state else local_t2p_l267_652bd99482_25.get()
                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
                if value_41:
                    value_42 = local_t2p_l261_2cf8e99793_0
                    value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
                    value_45 = not (value_44)
                    value_46 = value_45
                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                    local_t2p_l267_652bd99482_25._value = value_47
                    local_t2p_l267_652bd99482_25._state = 0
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
        value_48 = local_t2p_l267_652bd99482_25._value if not local_t2p_l267_652bd99482_25._state else local_t2p_l267_652bd99482_25.get()
        value_49 = value_48
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
        if value_50:
            value_51 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
            local_t2p_l268_7121389634_51 = value_51
            value_53 = local_t2p_l268_7121389634_51
            value_54 = "warn"
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
            value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
            local_t2p_l269_2fffba3d24_56 = value_56
            value_58 = local_t2p_l268_7121389634_51
            value_59 = local_t2p_l269_2fffba3d24_56
            value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
            local_t2p_l270_e75ef8568a_60 = value_60
            value_62 = local_t2p_l270_e75ef8568a_60
            value_63 = local_t2p_l268_7121389634_51
            value_64 = local_t2p_l269_2fffba3d24_56
            value_65 = "[zustand devtools middleware] \"__setState\" action type is reserved to set state from the devtools. Avoid using it."
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            value_67 = _Cell(value_66)
            value_68 = _Vector([value_67], 1)
            local_t2p_l271_bf8de92c10_68 = _Cell(value_68)
            value_70 = local_t2p_l271_bf8de92c10_68
            value_71 = value_70
            value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_71, True)
            value_73 = value_72
            value_74 = True
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
            local_t2p_l272_de3e04135b_75 = value_75
            value_77 = local_t2p_l261_2cf8e99793_0
            value_78 = local_t2p_l272_de3e04135b_75
            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_77, value_78, True)
            value_80 = local_t2p_l272_de3e04135b_75
            value_81 = value_80
            value_82 = value_81
        else:
            pass
        value_83 = local_t2p_l262_1a84a42345_1
        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_86 = _Vector([], 0)
        local_t2p_l273_599ca134c8_86 = _Cell(value_86)
        value_88 = local_t2p_l273_599ca134c8_86
        value_89 = local_t2p_l266_fee92970db_5
        value_90 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_88, value_89, True)
        value_91 = local_t2p_l273_599ca134c8_86
        value_92 = value_91
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_84, value_85, value_92, "originalDispatch", True, True)
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_94
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a = False
def fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a(state, local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1, local_t2p_l310_3975a271aa_2, local_t2p_l311_53ad2dc0e0_3, local_t2p_l312_ab6f8b126c_4, local_t2p_l313_f74b5ddcdd_5, local_t2p_l314_1c638b37ab_6, local_t2p_l315_124c45f2b1_7, local_t2p_l316_152145f1e3_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a"
    if not _by_value:
        local_t2p_l308_3e54626ab3_0 = local_t2p_l308_3e54626ab3_0._value if not local_t2p_l308_3e54626ab3_0._state else local_t2p_l308_3e54626ab3_0.get()
        local_t2p_l309_1a90556cb8_1 = local_t2p_l309_1a90556cb8_1._value if not local_t2p_l309_1a90556cb8_1._state else local_t2p_l309_1a90556cb8_1.get()
        local_t2p_l310_3975a271aa_2 = local_t2p_l310_3975a271aa_2._value if not local_t2p_l310_3975a271aa_2._state else local_t2p_l310_3975a271aa_2.get()
        local_t2p_l311_53ad2dc0e0_3 = local_t2p_l311_53ad2dc0e0_3._value if not local_t2p_l311_53ad2dc0e0_3._state else local_t2p_l311_53ad2dc0e0_3.get()
        local_t2p_l312_ab6f8b126c_4 = local_t2p_l312_ab6f8b126c_4._value if not local_t2p_l312_ab6f8b126c_4._state else local_t2p_l312_ab6f8b126c_4.get()
        local_t2p_l316_152145f1e3_8 = local_t2p_l316_152145f1e3_8._value if not local_t2p_l316_152145f1e3_8._state else local_t2p_l316_152145f1e3_8.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a = True
    try:
        value_10 = local_t2p_l309_1a90556cb8_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = 0.0
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = value_14
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            value_20 = local_t2p_l312_ab6f8b126c_4
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = local_t2p_l316_152145f1e3_8
            value_24 = _Cell(value_23)
            value_25 = _Vector([value_24], 1)
            local_t2p_l317_421895d534_25 = _Cell(value_25)
            value_27 = local_t2p_l317_421895d534_25
            value_28 = value_27
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_28, "setStateFromDevtools", True, True)
            value_30 = local_t2p_l311_53ad2dc0e0_3
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
            value_32 = _Cell(value_31)
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_34 = _Cell(value_33)
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_32, value_34)
            value_36 = value_35
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
            if value_38:
                value_40 = 0.0
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_43 = value_42
                value_39 = value_43
            else:
                value_44 = local_t2p_l311_53ad2dc0e0_3
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
                local_t2p_l318_9016ab678c_45 = value_45
                value_47 = local_t2p_l318_9016ab678c_45
                value_48 = "init"
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
                local_t2p_l319_55f9447d0a_50 = value_50
                value_52 = local_t2p_l318_9016ab678c_45
                value_53 = local_t2p_l319_55f9447d0a_50
                value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
                local_t2p_l320_011cf9de93_54 = value_54
                value_56 = local_t2p_l320_011cf9de93_54
                value_57 = local_t2p_l318_9016ab678c_45
                value_58 = local_t2p_l319_55f9447d0a_50
                value_59 = local_t2p_l308_3e54626ab3_0
                local_t2p_l321_fbd27d887b_59 = value_59
                value_61 = local_t2p_l321_fbd27d887b_59
                value_62 = "getState"
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
                local_t2p_l322_de35ee4485_64 = value_64
                value_66 = local_t2p_l321_fbd27d887b_59
                value_67 = local_t2p_l322_de35ee4485_64
                value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
                local_t2p_l323_ed570822ba_68 = value_68
                value_70 = local_t2p_l323_ed570822ba_68
                value_71 = local_t2p_l321_fbd27d887b_59
                value_72 = local_t2p_l322_de35ee4485_64
                value_73 = _Vector([], 0)
                local_t2p_l324_b4cf9a5979_73 = _Cell(value_73)
                value_75 = local_t2p_l324_b4cf9a5979_73
                value_76 = value_75
                value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_76, True)
                value_78 = value_77
                value_79 = _Cell(value_78)
                value_80 = _Vector([value_79], 1)
                local_t2p_l325_70cef00322_80 = _Cell(value_80)
                value_82 = local_t2p_l325_70cef00322_80
                value_83 = value_82
                value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_83, True)
                value_85 = value_84
                value_39 = value_85
            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_86
        else:
            pass
        value_87 = local_t2p_l312_ab6f8b126c_4
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_90 = local_t2p_l316_152145f1e3_8
        value_91 = local_t2p_l309_1a90556cb8_1
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
        value_93 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_90, value_92, True)
        value_94 = _Cell(value_93)
        value_95 = _Vector([value_94], 1)
        local_t2p_l326_c078a6d1d4_95 = _Cell(value_95)
        value_97 = local_t2p_l326_c078a6d1d4_95
        value_98 = value_97
        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_88, value_89, value_98, "setStateFromDevtools", True, True)
        value_100 = local_t2p_l311_53ad2dc0e0_3
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
        value_102 = _Cell(value_101)
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_104 = _Cell(value_103)
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_102, value_104)
        value_106 = value_105
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
        if value_108:
            value_110 = 0.0
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_110,))
            value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_113 = value_112
            value_109 = value_113
        else:
            value_114 = local_t2p_l311_53ad2dc0e0_3
            value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
            local_t2p_l327_e6eb69a503_115 = value_115
            value_117 = local_t2p_l327_e6eb69a503_115
            value_118 = "init"
            value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
            value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_117, value_119, True)
            local_t2p_l328_670452ffce_120 = value_120
            value_122 = local_t2p_l327_e6eb69a503_115
            value_123 = local_t2p_l328_670452ffce_120
            value_124 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_122, value_123, True)
            local_t2p_l329_66e44cccec_124 = value_124
            value_126 = local_t2p_l329_66e44cccec_124
            value_127 = local_t2p_l327_e6eb69a503_115
            value_128 = local_t2p_l328_670452ffce_120
            value_129 = state.global____npm_cache_packages_087394cbb9aede56c3_8cddb70353
            value_129 = value_129._value if not value_129._state else value_129.get()
            value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_129, "getTrackedConnectionState", True)
            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_132 = local_t2p_l310_3975a271aa_2
            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132, True)
            value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "name", True)
            value_135 = _Cell(value_134)
            value_136 = _Vector([value_135], 1)
            local_t2p_l330_a7a556d2e6_136 = _Cell(value_136)
            value_138 = local_t2p_l330_a7a556d2e6_136
            value_139 = value_138
            value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_130, value_131, value_139, "getTrackedConnectionState", True, True)
            value_141 = _Cell(value_140)
            value_142 = _Vector([value_141], 1)
            local_t2p_l331_04a0b96ad3_142 = _Cell(value_142)
            value_144 = local_t2p_l331_04a0b96ad3_142
            value_145 = value_144
            value_146 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_126, value_127, value_128, value_145, True)
            value_147 = value_146
            value_109 = value_147
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_148
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_53efaff063 = False
def fn____npm_cache_packages_087394cbb9aede56c3_53efaff063(state, local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, local_t2p_l712_bf83713cf2_3, local_t2p_l713_5ca124dbfe_4, local_t2p_l714_8cfc59fefb_5, local_t2p_l715_cfe8407563_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_53efaff063"
    if not _by_value:
        local_t2p_l709_b1faa52625_0 = local_t2p_l709_b1faa52625_0._value if not local_t2p_l709_b1faa52625_0._state else local_t2p_l709_b1faa52625_0.get()
        local_t2p_l710_4392852b6a_1 = local_t2p_l710_4392852b6a_1._value if not local_t2p_l710_4392852b6a_1._state else local_t2p_l710_4392852b6a_1.get()
        local_t2p_l714_8cfc59fefb_5 = local_t2p_l714_8cfc59fefb_5._value if not local_t2p_l714_8cfc59fefb_5._state else local_t2p_l714_8cfc59fefb_5.get()
        local_t2p_l715_cfe8407563_6 = local_t2p_l715_cfe8407563_6._value if not local_t2p_l715_cfe8407563_6._state else local_t2p_l715_cfe8407563_6.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_53efaff063, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_53efaff063:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_53efaff063 = True
    try:
        value_8 = local_t2p_l710_4392852b6a_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        local_t2p_l716_627dc18c6e_9 = value_9
        value_11 = local_t2p_l716_627dc18c6e_9
        value_12 = "setItem"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l717_52e2ccf3b4_14 = value_14
        value_16 = local_t2p_l716_627dc18c6e_9
        value_17 = local_t2p_l717_52e2ccf3b4_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l718_7619bdef54_18 = value_18
        value_20 = local_t2p_l718_7619bdef54_18
        value_21 = local_t2p_l716_627dc18c6e_9
        value_22 = local_t2p_l717_52e2ccf3b4_14
        value_23 = local_t2p_l714_8cfc59fefb_5
        value_24 = _Cell(value_23)
        value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l719_923b901014_25 = value_25
        value_27 = local_t2p_l719_923b901014_25
        value_28 = "stringify"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l720_5eb1284116_30 = value_30
        value_32 = local_t2p_l719_923b901014_25
        value_33 = local_t2p_l720_5eb1284116_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l721_7cc20d5e03_34 = value_34
        value_36 = local_t2p_l721_7cc20d5e03_34
        value_37 = local_t2p_l719_923b901014_25
        value_38 = local_t2p_l720_5eb1284116_30
        value_39 = local_t2p_l715_cfe8407563_6
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l709_b1faa52625_0
        value_42 = _Cell(value_41)
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_44 = _Cell(value_43)
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_42, value_44)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_50 = 0.0
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_53 = value_52
            value_49 = value_53
        else:
            value_54 = local_t2p_l709_b1faa52625_0
            value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "replacer", True)
            value_49 = value_55
        value_56 = _Cell(value_49)
        value_57 = _Vector([value_40, value_56], 2)
        local_t2p_l722_eadf510c11_57 = _Cell(value_57)
        value_59 = local_t2p_l722_eadf510c11_57
        value_60 = value_59
        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_60, True)
        value_62 = value_61
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_24, value_63], 2)
        local_t2p_l723_b1605f31d7_64 = _Cell(value_64)
        value_66 = local_t2p_l723_b1605f31d7_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_67, True)
        value_69 = value_68
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929 = False
def fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929(state, local_t2p_l950_7de07bd2bf_0, local_t2p_l951_11288e5c97_1, local_t2p_l952_472874aa9d_2, local_t2p_l953_200146000a_3, local_t2p_l954_f29885f9c6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929"
    if not _by_value:
        local_t2p_l950_7de07bd2bf_0 = local_t2p_l950_7de07bd2bf_0._value if not local_t2p_l950_7de07bd2bf_0._state else local_t2p_l950_7de07bd2bf_0.get()
        local_t2p_l951_11288e5c97_1 = local_t2p_l951_11288e5c97_1._value if not local_t2p_l951_11288e5c97_1._state else local_t2p_l951_11288e5c97_1.get()
        local_t2p_l952_472874aa9d_2 = local_t2p_l952_472874aa9d_2._value if not local_t2p_l952_472874aa9d_2._state else local_t2p_l952_472874aa9d_2.get()
        local_t2p_l954_f29885f9c6_4 = local_t2p_l954_f29885f9c6_4._value if not local_t2p_l954_f29885f9c6_4._state else local_t2p_l954_f29885f9c6_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929, unit_51fda80c043a, unit_b37e5fdd30c9
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929 = True
    try:
        value_6 = local_t2p_l950_7de07bd2bf_0
        value_7 = local_t2p_l954_f29885f9c6_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l951_11288e5c97_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l952_472874aa9d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l954_f29885f9c6_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_04f587f0e2(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0 = False
def fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0(state, local_t2p_l1243_5b54c06045_0, local_t2p_l1244_e0127f2446_1, local_t2p_l1245_da2743213b_2, local_t2p_l1246_5287da8115_3, local_t2p_l1247_0bd84eebd7_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0"
    if not _by_value:
        local_t2p_l1243_5b54c06045_0 = local_t2p_l1243_5b54c06045_0._value if not local_t2p_l1243_5b54c06045_0._state else local_t2p_l1243_5b54c06045_0.get()
        local_t2p_l1244_e0127f2446_1 = local_t2p_l1244_e0127f2446_1._value if not local_t2p_l1244_e0127f2446_1._state else local_t2p_l1244_e0127f2446_1.get()
        local_t2p_l1245_da2743213b_2 = local_t2p_l1245_da2743213b_2._value if not local_t2p_l1245_da2743213b_2._state else local_t2p_l1245_da2743213b_2.get()
        local_t2p_l1247_0bd84eebd7_4 = local_t2p_l1247_0bd84eebd7_4._value if not local_t2p_l1247_0bd84eebd7_4._state else local_t2p_l1247_0bd84eebd7_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0, unit_51fda80c043a, unit_5e1635a7b8e7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0 = True
    try:
        value_6 = local_t2p_l1243_5b54c06045_0
        value_7 = local_t2p_l1247_0bd84eebd7_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1244_e0127f2446_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1245_da2743213b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1247_0bd84eebd7_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_997fb7a79f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_352122946a = False
def fn____npm_cache_packages_087394cbb9aede56c3_352122946a(state, local_t2p_l1318_7602cd944c_0, local_t2p_l1319_8e6c12d567_1, local_t2p_l1320_0e63055124_2, local_t2p_l1321_25514f801d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_352122946a"
    if not _by_value:
        local_t2p_l1318_7602cd944c_0 = local_t2p_l1318_7602cd944c_0._value if not local_t2p_l1318_7602cd944c_0._state else local_t2p_l1318_7602cd944c_0.get()
        local_t2p_l1319_8e6c12d567_1 = local_t2p_l1319_8e6c12d567_1._value if not local_t2p_l1319_8e6c12d567_1._state else local_t2p_l1319_8e6c12d567_1.get()
        local_t2p_l1321_25514f801d_3 = local_t2p_l1321_25514f801d_3._value if not local_t2p_l1321_25514f801d_3._state else local_t2p_l1321_25514f801d_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_352122946a, unit_51912b912434, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_352122946a:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_d as unit_51912b912434
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_352122946a = True
    try:
        value_5 = local_t2p_l1321_25514f801d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1318_7602cd944c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1319_8e6c12d567_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1321_25514f801d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_0053d8c3ad(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc = False
def fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc(state, local_t2p_l1374_66dc219c2c_0, local_t2p_l1375_ec670c2adc_1, local_t2p_l1376_1843ceeb01_2, local_t2p_l1377_36a11e78b3_3, local_t2p_l1378_074fdf6454_4, local_t2p_l1379_4a04cc4616_5, local_t2p_l1380_0cf11bbdad_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc"
    if not _by_value:
        local_t2p_l1374_66dc219c2c_0 = local_t2p_l1374_66dc219c2c_0._value if not local_t2p_l1374_66dc219c2c_0._state else local_t2p_l1374_66dc219c2c_0.get()
        local_t2p_l1375_ec670c2adc_1 = local_t2p_l1375_ec670c2adc_1._value if not local_t2p_l1375_ec670c2adc_1._state else local_t2p_l1375_ec670c2adc_1.get()
        local_t2p_l1379_4a04cc4616_5 = local_t2p_l1379_4a04cc4616_5._value if not local_t2p_l1379_4a04cc4616_5._state else local_t2p_l1379_4a04cc4616_5.get()
        local_t2p_l1380_0cf11bbdad_6 = local_t2p_l1380_0cf11bbdad_6._value if not local_t2p_l1380_0cf11bbdad_6._state else local_t2p_l1380_0cf11bbdad_6.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc = True
    try:
        value_8 = local_t2p_l1375_ec670c2adc_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1379_4a04cc4616_5
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1380_0cf11bbdad_6
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_12, value_14], 2)
        local_t2p_l1381_01a430b33d_15 = _Cell(value_15)
        value_17 = local_t2p_l1381_01a430b33d_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_18, "savedSetState", True, True)
        value_20 = local_t2p_l1374_66dc219c2c_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = _Vector([], 0)
        local_t2p_l1382_39d7107cdb_23 = _Cell(value_23)
        value_25 = local_t2p_l1382_39d7107cdb_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_26, "setItem", True, True)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value
