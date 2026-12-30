# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a753fe504c = False
def fn____npm_cache_packages_e149b34141797f1bdf_a753fe504c(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a753fe504c"
    if not _by_value:
        local_t2p_l146_e0c98ecf34_0 = local_t2p_l146_e0c98ecf34_0._value if not local_t2p_l146_e0c98ecf34_0._state else local_t2p_l146_e0c98ecf34_0.get()
        local_t2p_l147_f90dc91665_1 = local_t2p_l147_f90dc91665_1._value if not local_t2p_l147_f90dc91665_1._state else local_t2p_l147_f90dc91665_1.get()
        local_t2p_l148_6d4368a803_2 = local_t2p_l148_6d4368a803_2._value if not local_t2p_l148_6d4368a803_2._state else local_t2p_l148_6d4368a803_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a753fe504c, unit_5c9e608c7107, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a753fe504c:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a753fe504c = True
    try:
        value_4 = local_t2p_l148_6d4368a803_2
        value_5 = local_t2p_l148_6d4368a803_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "e_1373", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l148_6d4368a803_2
        value_9 = local_t2p_l146_e0c98ecf34_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l147_f90dc91665_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_fc09e0d34d(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_fc09e0d34d, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_fc09e0d34d), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_de95ae39b6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_de95ae39b6(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_de95ae39b6"
    if not _by_value:
        local_t2p_l149_a3697c3e83_0 = local_t2p_l149_a3697c3e83_0._value if not local_t2p_l149_a3697c3e83_0._state else local_t2p_l149_a3697c3e83_0.get()
        local_t2p_l150_e87f8ce08f_1 = local_t2p_l150_e87f8ce08f_1._value if not local_t2p_l150_e87f8ce08f_1._state else local_t2p_l150_e87f8ce08f_1.get()
        local_t2p_l151_9fc4f6207a_2 = local_t2p_l151_9fc4f6207a_2._value if not local_t2p_l151_9fc4f6207a_2._state else local_t2p_l151_9fc4f6207a_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_de95ae39b6, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_de95ae39b6:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_de95ae39b6 = True
    try:
        value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_4, True)
        local_t2p_l152_3241db987f_5 = value_5
        value_7 = local_t2p_l152_3241db987f_5
        value_8 = "captureStackTrace"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l153_32630c5be0_10 = value_10
        value_12 = local_t2p_l152_3241db987f_5
        value_13 = local_t2p_l153_32630c5be0_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l154_d6377fcd0c_14 = value_14
        value_16 = local_t2p_l154_d6377fcd0c_14
        value_17 = local_t2p_l152_3241db987f_5
        value_18 = local_t2p_l153_32630c5be0_10
        value_19 = local_t2p_l151_9fc4f6207a_2
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "e_1373", True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l151_9fc4f6207a_2
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "params_1095", True)
        local_t2p_l155_a896252f35_23 = value_23
        value_25 = local_t2p_l155_a896252f35_23
        value_26 = value_25.tag
        value_27 = value_26 == 0
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l155_a896252f35_23
            value_30 = value_29.tag
            value_31 = value_30 == 1
            value_28 = value_31
        if value_28:
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_32 = value_33
        else:
            value_34 = local_t2p_l155_a896252f35_23
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "callee", True)
            value_32 = value_35
        value_36 = value_32
        local_t2p_l156_cfe87aebb9_36 = value_36
        value_38 = local_t2p_l156_cfe87aebb9_36
        value_39 = value_38.tag
        value_40 = value_39 == 0
        value_41 = value_40
        if not value_40:
            value_42 = local_t2p_l156_cfe87aebb9_36
            value_43 = value_42.tag
            value_44 = value_43 == 1
            value_41 = value_44
        if value_41:
            value_46 = local_t2p_l150_e87f8ce08f_1
            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
            value_45 = value_47
        else:
            value_48 = local_t2p_l156_cfe87aebb9_36
            value_45 = value_48
        value_49 = value_45
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_21, value_50], 2)
        local_t2p_l157_50fb04dc1b_51 = _Cell(value_51)
        value_53 = local_t2p_l157_50fb04dc1b_51
        value_54 = value_53
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_54, True)
        value_56 = value_55
        value_57 = local_t2p_l151_9fc4f6207a_2
        value_58 = local_t2p_l149_a3697c3e83_0
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l150_e87f8ce08f_1
        value_61 = _Cell(value_60)
        def value_62(capture0, capture1):
            def invoke(argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_a753fe504c(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_63 = capture0._value if not capture0._state else capture0.get()
                value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                value_65 = _Cell(value_64)
                value_66 = capture1._value if not capture1._state else capture1.get()
                value_67 = _Cell(value_66)
                return value_62(value_65, value_67)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a753fe504c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a753fe504c), (state, capture0, capture1,))
        value_68 = value_62(value_59, value_61)
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_68, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_64eb98487b = False
def fn____npm_cache_packages_e149b34141797f1bdf_64eb98487b(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_64eb98487b"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
        local_t2p_l181_d33c509333_2 = local_t2p_l181_d33c509333_2._value if not local_t2p_l181_d33c509333_2._state else local_t2p_l181_d33c509333_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_64eb98487b, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a1cb8cd74ab7, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_64eb98487b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_64eb98487b = True
    try:
        value_4 = local_t2p_l181_d33c509333_2
        value_5 = local_t2p_l181_d33c509333_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "params_1095", True)
        local_t2p_l182_cadb927072_6 = value_6
        value_8 = local_t2p_l182_cadb927072_6
        value_9 = value_8.tag
        value_10 = value_9 == 0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l182_cadb927072_6
            value_13 = value_12.tag
            value_14 = value_13 == 1
            value_11 = value_14
        if value_11:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = value_16
        else:
            value_17 = local_t2p_l182_cadb927072_6
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "Err", True)
            value_15 = value_18
        value_19 = value_15
        local_t2p_l183_c8ce4b4dfb_19 = value_19
        value_21 = local_t2p_l183_c8ce4b4dfb_19
        value_22 = value_21.tag
        value_23 = value_22 == 0
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l183_c8ce4b4dfb_19
            value_26 = value_25.tag
            value_27 = value_26 == 1
            value_24 = value_27
        if value_24:
            value_29 = local_t2p_l179_3f91bb9e57_0
            value_28 = value_29
        else:
            value_30 = local_t2p_l183_c8ce4b4dfb_19
            value_28 = value_30
        value_31 = value_28
        value_32 = local_t2p_l181_d33c509333_2
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, "result_1191", True)
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "issues", True)
        local_t2p_l184_b59a86a168_34 = value_34
        value_36 = local_t2p_l184_b59a86a168_34
        value_37 = "map"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l185_cf50a3ed13_39 = value_39
        value_41 = local_t2p_l184_b59a86a168_34
        value_42 = local_t2p_l185_cf50a3ed13_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l186_9ff616a9ae_43 = value_43
        value_45 = local_t2p_l186_9ff616a9ae_43
        value_46 = local_t2p_l184_b59a86a168_34
        value_47 = local_t2p_l185_cf50a3ed13_39
        value_48 = local_t2p_l181_d33c509333_2
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_48, "ctx_1122", True)
        value_50 = _Cell(value_49)
        def value_51(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_fda5b77ad8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _Cell(value_52)
                return value_51(value_53)
            return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_fda5b77ad8, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_fda5b77ad8), (state, capture0,))
        value_54 = value_51(value_50)
        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(iss) => util.finalizeIssue(iss, ctx, core.config())", False, True, value_54, True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_56], 1)
        local_t2p_l187_a8ac76b31e_57 = _Cell(value_57)
        value_59 = local_t2p_l187_a8ac76b31e_57
        value_60 = value_59
        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_60, True)
        value_62 = value_61
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l188_42f5e9db0d_64 = _Cell(value_64)
        value_66 = local_t2p_l188_42f5e9db0d_64
        value_67 = value_66
        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_31, value_67, True)
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_68, True)
        value_70 = local_t2p_l181_d33c509333_2
        value_71 = local_t2p_l179_3f91bb9e57_0
        value_72 = _Cell(value_71)
        value_73 = local_t2p_l180_1b5db7117d_1
        value_74 = _Cell(value_73)
        def value_75(capture0, capture1):
            def invoke(argument2):
                return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_65bfb235ed(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_76 = capture0._value if not capture0._state else capture0.get()
                value_77 = _storage._copy_e18b50ad06c684(value_76, True)
                value_78 = _Cell(value_77)
                value_79 = capture1._value if not capture1._state else capture1.get()
                value_80 = _Cell(value_79)
                return value_75(value_78, value_80)
            return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_65bfb235ed, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_65bfb235ed), (state, capture0, capture1,))
        value_81 = value_75(value_72, value_74)
        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_70, value_81, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_761f169fd7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_761f169fd7(state, local_t2p_l394_ee865972b1_0, local_t2p_l395_a63f6b0a08_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_761f169fd7"
    if not _by_value:
        local_t2p_l394_ee865972b1_0 = local_t2p_l394_ee865972b1_0._value if not local_t2p_l394_ee865972b1_0._state else local_t2p_l394_ee865972b1_0.get()
        local_t2p_l395_a63f6b0a08_1 = local_t2p_l395_a63f6b0a08_1._value if not local_t2p_l395_a63f6b0a08_1._state else local_t2p_l395_a63f6b0a08_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_761f169fd7, unit_0c8101eb7a9e, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_761f169fd7:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_761f169fd7 = True
    try:
        value_3 = local_t2p_l395_a63f6b0a08_1
        value_4 = local_t2p_l395_a63f6b0a08_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "schema_3336", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_zod", True)
        local_t2p_l396_9ca710b6bd_6 = value_6
        value_8 = local_t2p_l396_9ca710b6bd_6
        value_9 = "run"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l397_42544d1d8d_11 = value_11
        value_13 = local_t2p_l396_9ca710b6bd_6
        value_14 = local_t2p_l397_42544d1d8d_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l398_6356d2a8f4_15 = value_15
        value_17 = local_t2p_l398_6356d2a8f4_15
        value_18 = local_t2p_l396_9ca710b6bd_6
        value_19 = local_t2p_l397_42544d1d8d_11
        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l399_3667e9a70a_20 = value_20
        value_22 = local_t2p_l399_3667e9a70a_20
        value_23 = local_t2p_l395_a63f6b0a08_1
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, "value_3344", True)
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "value", value_24, True)
        value_26 = local_t2p_l399_3667e9a70a_20
        value_27 = _Vector([], 0)
        local_t2p_l400_502dc902b0_27 = _Cell(value_27)
        value_29 = local_t2p_l400_502dc902b0_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_30, True)
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "issues", value_31, True)
        value_33 = local_t2p_l399_3667e9a70a_20
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l395_a63f6b0a08_1
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_36, "ctx_3372", True)
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_35, value_38], 2)
        local_t2p_l401_708029a851_39 = _Cell(value_39)
        value_41 = local_t2p_l401_708029a851_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_42, True)
        value_44 = value_43
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_44, True)
        value_46 = local_t2p_l395_a63f6b0a08_1
        value_47 = local_t2p_l394_ee865972b1_0
        value_48 = _Cell(value_47)
        def value_49(capture0):
            def invoke(argument1):
                return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_670d20a8e0(state, capture0, _Cell(argument1))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                value_52 = _Cell(value_51)
                return value_49(value_52)
            return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_670d20a8e0, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_670d20a8e0), (state, capture0,))
        value_53 = value_49(value_48)
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_53, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0(state, local_t2p_l455_0676711305_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0"
    if not _by_value:
        local_t2p_l455_0676711305_0 = local_t2p_l455_0676711305_0._value if not local_t2p_l455_0676711305_0._state else local_t2p_l455_0676711305_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0, unit_a1cb8cd74ab7, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0 = True
    try:
        value_2 = local_t2p_l455_0676711305_0
        value_3 = local_t2p_l455_0676711305_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "result_5711", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "issues", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "length", True)
        value_7 = 0.0
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_11, True)
        value_13 = local_t2p_l455_0676711305_0
        def value_14():
            def invoke(argument0):
                return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_f9105ebdf9(state, _Cell(argument0))
            def clone():
                return value_14()
            return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_f9105ebdf9, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_f9105ebdf9), (state, ))
        value_15 = value_14()
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_20bfe3efad = False
def fn____npm_cache_packages_e149b34141797f1bdf_20bfe3efad(state, local_t2p_l479_05409d6a8c_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_20bfe3efad"
    if not _by_value:
        local_t2p_l479_05409d6a8c_0 = local_t2p_l479_05409d6a8c_0._value if not local_t2p_l479_05409d6a8c_0._state else local_t2p_l479_05409d6a8c_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_20bfe3efad, unit_a1cb8cd74ab7, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_20bfe3efad:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_20bfe3efad = True
    try:
        value_2 = local_t2p_l479_05409d6a8c_0
        value_3 = local_t2p_l479_05409d6a8c_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "schema_5558", value_4, True)
        value_6 = local_t2p_l479_05409d6a8c_0
        def value_7():
            def invoke(argument0):
                return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_4dc7aca56a(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_4dc7aca56a, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_4dc7aca56a), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_374692f94b = False
def fn____npm_cache_packages_e149b34141797f1bdf_374692f94b(state, local_t2p_l628_7e537a3793_0, local_t2p_l629_84820646ce_1, local_t2p_l630_3cf3c6f06c_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_374692f94b"
    if not _by_value:
        local_t2p_l628_7e537a3793_0 = local_t2p_l628_7e537a3793_0._value if not local_t2p_l628_7e537a3793_0._state else local_t2p_l628_7e537a3793_0.get()
        local_t2p_l629_84820646ce_1 = local_t2p_l629_84820646ce_1._value if not local_t2p_l629_84820646ce_1._state else local_t2p_l629_84820646ce_1.get()
        local_t2p_l630_3cf3c6f06c_2 = local_t2p_l630_3cf3c6f06c_2._value if not local_t2p_l630_3cf3c6f06c_2._state else local_t2p_l630_3cf3c6f06c_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_374692f94b, unit_a1cb8cd74ab7, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_374692f94b:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_374692f94b = True
    try:
        value_4 = local_t2p_l630_3cf3c6f06c_2
        value_5 = local_t2p_l628_7e537a3793_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l629_84820646ce_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2):
                return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_6f407edff0(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _Cell(value_12)
                return value_9(value_11, value_13)
            return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_6f407edff0, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_6f407edff0), (state, capture0, capture1,))
        value_14 = value_9(value_6, value_8)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b55c809051 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b55c809051(state, local_t2p_l646_9f9576e58c_0, local_t2p_l647_f7fab69391_1, local_t2p_l648_ad779565a6_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b55c809051"
    if not _by_value:
        local_t2p_l646_9f9576e58c_0 = local_t2p_l646_9f9576e58c_0._value if not local_t2p_l646_9f9576e58c_0._state else local_t2p_l646_9f9576e58c_0.get()
        local_t2p_l647_f7fab69391_1 = local_t2p_l647_f7fab69391_1._value if not local_t2p_l647_f7fab69391_1._state else local_t2p_l647_f7fab69391_1.get()
        local_t2p_l648_ad779565a6_2 = local_t2p_l648_ad779565a6_2._value if not local_t2p_l648_ad779565a6_2._state else local_t2p_l648_ad779565a6_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b55c809051, unit_9d4e3b4a2f2b, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b55c809051:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b55c809051 = True
    try:
        value_4 = local_t2p_l648_ad779565a6_2
        value_5 = local_t2p_l648_ad779565a6_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:7058:7063:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l648_ad779565a6_2
        value_9 = local_t2p_l646_9f9576e58c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l647_f7fab69391_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_67c74f4ad3(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_67c74f4ad3, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_67c74f4ad3), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_59a644de7f = False
def fn____npm_cache_packages_e149b34141797f1bdf_59a644de7f(state, local_t2p_l672_cebd02ed0f_0, local_t2p_l673_c96414d41c_1, local_t2p_l674_d1ce2788bf_2, local_t2p_l675_4094721b58_3, local_t2p_l676_0cbaeab165_4, local_t2p_l677_94601467aa_5, local_t2p_l678_6c87c6a3ff_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_59a644de7f"
    if not _by_value:
        local_t2p_l672_cebd02ed0f_0 = local_t2p_l672_cebd02ed0f_0._value if not local_t2p_l672_cebd02ed0f_0._state else local_t2p_l672_cebd02ed0f_0.get()
        local_t2p_l676_0cbaeab165_4 = local_t2p_l676_0cbaeab165_4._value if not local_t2p_l676_0cbaeab165_4._state else local_t2p_l676_0cbaeab165_4.get()
        local_t2p_l677_94601467aa_5 = local_t2p_l677_94601467aa_5._value if not local_t2p_l677_94601467aa_5._state else local_t2p_l677_94601467aa_5.get()
        local_t2p_l678_6c87c6a3ff_6 = local_t2p_l678_6c87c6a3ff_6._value if not local_t2p_l678_6c87c6a3ff_6._state else local_t2p_l678_6c87c6a3ff_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a644de7f, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a644de7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_59a644de7f = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctx", False, True)
        local_t2p_l679_59386d15de_8 = value_8
        value_10 = local_t2p_l679_59386d15de_8
        value_11 = local_t2p_l678_6c87c6a3ff_6
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l680_60d4bff0cf_14 = value_14
            value_16 = local_t2p_l680_60d4bff0cf_14
            value_17 = local_t2p_l678_6c87c6a3ff_6
            value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_16, value_17, True)
            value_19 = local_t2p_l680_60d4bff0cf_14
            value_20 = "backward"
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_19, "direction", value_21, True)
            value_23 = local_t2p_l680_60d4bff0cf_14
            value_24 = value_23
            value_13 = value_24
        else:
            value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l681_68a5fc9c41_25 = value_25
            value_27 = local_t2p_l681_68a5fc9c41_25
            value_28 = "backward"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "direction", value_29, True)
            value_31 = local_t2p_l681_68a5fc9c41_25
            value_32 = value_31
            value_13 = value_32
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_13, True)
        value_34 = state.global____npm_cache_packages_e149b34141797f1bdf_00effc7110
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_34, "_safeParse", True)
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_37 = local_t2p_l672_cebd02ed0f_0
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l682_ba80ab6d2f_39 = _Cell(value_39)
        value_41 = local_t2p_l682_ba80ab6d2f_39
        value_42 = value_41
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_35, value_36, value_42, "_safeParse", True, True)
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_45 = local_t2p_l676_0cbaeab165_4
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l677_94601467aa_5
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l679_59386d15de_8
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_46, value_48, value_51], 3)
        local_t2p_l683_80b808841d_52 = _Cell(value_52)
        value_54 = local_t2p_l683_80b808841d_52
        value_55 = value_54
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_43, value_44, value_55, "_safeParse(...)", True, True)
        return value_56
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_57
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a9172a0b5e = False
def fn____npm_cache_packages_e149b34141797f1bdf_a9172a0b5e(state, local_t2p_l741_e8080ec6eb_0, local_t2p_l742_10aee942ea_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a9172a0b5e"
    if not _by_value:
        local_t2p_l741_e8080ec6eb_0 = local_t2p_l741_e8080ec6eb_0._value if not local_t2p_l741_e8080ec6eb_0._state else local_t2p_l741_e8080ec6eb_0.get()
        local_t2p_l742_10aee942ea_1 = local_t2p_l742_10aee942ea_1._value if not local_t2p_l742_10aee942ea_1._state else local_t2p_l742_10aee942ea_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9172a0b5e, unit_2bd129bcdd53, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9172a0b5e:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9172a0b5e = True
    try:
        value_3 = local_t2p_l742_10aee942ea_1
        value_4 = local_t2p_l742_10aee942ea_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:7800:7805:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l742_10aee942ea_1
        value_8 = local_t2p_l741_e8080ec6eb_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_45bfc9c7f5(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_45bfc9c7f5, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_45bfc9c7f5), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9bd3b04405 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9bd3b04405(state, local_t2p_l745_f8b0d923a9_0, local_t2p_l746_59fb67cb5d_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9bd3b04405"
    if not _by_value:
        local_t2p_l745_f8b0d923a9_0 = local_t2p_l745_f8b0d923a9_0._value if not local_t2p_l745_f8b0d923a9_0._state else local_t2p_l745_f8b0d923a9_0.get()
        local_t2p_l746_59fb67cb5d_1 = local_t2p_l746_59fb67cb5d_1._value if not local_t2p_l746_59fb67cb5d_1._state else local_t2p_l746_59fb67cb5d_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bd3b04405, unit_5c9e608c7107, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bd3b04405:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bd3b04405 = True
    try:
        value_3 = local_t2p_l746_59fb67cb5d_1
        value_4 = local_t2p_l746_59fb67cb5d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:7792:7798:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l746_59fb67cb5d_1
        value_8 = local_t2p_l745_f8b0d923a9_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_50fc8c8d9d(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_50fc8c8d9d, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_50fc8c8d9d), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_22ab9ad623 = False
def fn____npm_cache_packages_e149b34141797f1bdf_22ab9ad623(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_22ab9ad623"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_22ab9ad623, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_22ab9ad623:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_22ab9ad623 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ce3ab404a2
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_20a4c6fa9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_20a4c6fa9f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_20a4c6fa9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_20a4c6fa9f, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_20a4c6fa9f:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_20a4c6fa9f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4e07ca6357
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_578a41246d = False
def fn____npm_cache_packages_e149b34141797f1bdf_578a41246d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_578a41246d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_578a41246d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_578a41246d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_578a41246d = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "encodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
