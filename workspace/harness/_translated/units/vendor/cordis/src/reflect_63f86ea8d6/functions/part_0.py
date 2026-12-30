# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9bec1aec8d = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__9bec1aec8d(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3, local_t2p_l125_dfc203f750_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__9bec1aec8d"
    if not _by_value:
        local_t2p_l122_6062ad4e09_1 = local_t2p_l122_6062ad4e09_1._value if not local_t2p_l122_6062ad4e09_1._state else local_t2p_l122_6062ad4e09_1.get()
        local_t2p_l124_90f030d837_3 = local_t2p_l124_90f030d837_3._value if not local_t2p_l124_90f030d837_3._state else local_t2p_l124_90f030d837_3.get()
        local_t2p_l125_dfc203f750_4 = local_t2p_l125_dfc203f750_4._value if not local_t2p_l125_dfc203f750_4._state else local_t2p_l125_dfc203f750_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9bec1aec8d, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9bec1aec8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9bec1aec8d = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:4118", "isSpecialProperty", 1.0, "", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l124_90f030d837_3
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l126_a538c967b7_12 = _Cell(value_12)
        value_14 = local_t2p_l126_a538c967b7_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "isSpecialProperty", True, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = False
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
            return value_19
        else:
            pass
        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l127_ca7e0756c7_20 = value_20
        value_22 = local_t2p_l127_ca7e0756c7_20
        value_23 = "set"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l128_3a025aedb1_25 = value_25
        value_27 = local_t2p_l127_ca7e0756c7_20
        value_28 = local_t2p_l128_3a025aedb1_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l129_56603719a4_29 = value_29
        value_31 = local_t2p_l129_56603719a4_29
        value_32 = local_t2p_l127_ca7e0756c7_20
        value_33 = local_t2p_l128_3a025aedb1_25
        value_34 = local_t2p_l122_6062ad4e09_1
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "ctx", True)
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l122_6062ad4e09_1
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "prefix", True)
        value_39 = local_t2p_l124_90f030d837_3
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_38, value_39, True)
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l125_dfc203f750_4
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_36, value_41, value_43], 3)
        local_t2p_l130_57da4bd172_44 = _Cell(value_44)
        value_46 = local_t2p_l130_57da4bd172_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_47, True)
        value_49 = value_48
        return value_49
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_0 = local_t2p_l190_f685e4f0ec_0._value if not local_t2p_l190_f685e4f0ec_0._state else local_t2p_l190_f685e4f0ec_0.get()
        local_t2p_l191_cb775d94fb_1 = local_t2p_l191_cb775d94fb_1._value if not local_t2p_l191_cb775d94fb_1._state else local_t2p_l191_cb775d94fb_1.get()
        local_t2p_l193_447a231ebb_3 = local_t2p_l193_447a231ebb_3._value if not local_t2p_l193_447a231ebb_3._state else local_t2p_l193_447a231ebb_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b, unit_51fda80c043a, unit_633a2436f9b6
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b = True
    try:
        value_5 = local_t2p_l191_cb775d94fb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l193_447a231ebb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l190_f685e4f0ec_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l193_447a231ebb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_enhanceAcce_174cd348e0(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1059_c0214a527b = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1059_c0214a527b(state, local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, local_t2p_l246_0cb76d6b74_4, local_t2p_l247_8ba40fafca_5, local_t2p_l248_babe08786a_6, local_t2p_l249_fdaedc4341_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1059_c0214a527b"
    if not _by_value:
        local_t2p_l243_ca8ea9adc4_1 = local_t2p_l243_ca8ea9adc4_1._value if not local_t2p_l243_ca8ea9adc4_1._state else local_t2p_l243_ca8ea9adc4_1.get()
        local_t2p_l244_a1c0e986e2_2 = local_t2p_l244_a1c0e986e2_2._value if not local_t2p_l244_a1c0e986e2_2._state else local_t2p_l244_a1c0e986e2_2.get()
        local_t2p_l245_2dbae27358_3 = local_t2p_l245_2dbae27358_3._value if not local_t2p_l245_2dbae27358_3._state else local_t2p_l245_2dbae27358_3.get()
        local_t2p_l246_0cb76d6b74_4 = local_t2p_l246_0cb76d6b74_4._value if not local_t2p_l246_0cb76d6b74_4._state else local_t2p_l246_0cb76d6b74_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1059_c0214a527b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1059_c0214a527b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1059_c0214a527b = True
    try:
        value_9 = local_t2p_l244_a1c0e986e2_2
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "reflect", True)
        local_t2p_l250_56655f14ae_10 = value_10
        value_12 = local_t2p_l250_56655f14ae_10
        value_13 = "set"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l251_ee109d0e5e_15 = value_15
        value_17 = local_t2p_l250_56655f14ae_10
        value_18 = local_t2p_l251_ee109d0e5e_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l252_8ef0626be3_19 = value_19
        value_21 = local_t2p_l252_8ef0626be3_19
        value_22 = local_t2p_l250_56655f14ae_10
        value_23 = local_t2p_l251_ee109d0e5e_15
        value_24 = local_t2p_l245_2dbae27358_3
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l243_ca8ea9adc4_1
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l246_0cb76d6b74_4
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_26, value_28, value_31], 3)
        local_t2p_l253_976a7ba71d_32 = _Cell(value_32)
        value_34 = local_t2p_l253_976a7ba71d_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_35, True)
        value_37 = value_36
        return value_37
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a8b82587e4 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__a8b82587e4(state, local_t2p_l352_a99d0414e6_0, local_t2p_l353_e7ab0aad91_1, local_t2p_l354_3cc7795cc5_2, local_t2p_l355_f589554cb5_3, local_t2p_l356_bd67c8ae33_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__a8b82587e4"
    if not _by_value:
        local_t2p_l353_e7ab0aad91_1 = local_t2p_l353_e7ab0aad91_1._value if not local_t2p_l353_e7ab0aad91_1._state else local_t2p_l353_e7ab0aad91_1.get()
        local_t2p_l355_f589554cb5_3 = local_t2p_l355_f589554cb5_3._value if not local_t2p_l355_f589554cb5_3._state else local_t2p_l355_f589554cb5_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a8b82587e4, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a8b82587e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a8b82587e4 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l357_942e417ea2_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "impl", False, True)
        local_t2p_l358_0a0b7adb78_8 = value_8
        value_10 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, "normalizeServiceName", "normalizeServiceName", True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l354_3cc7795cc5_2._value if not local_t2p_l354_3cc7795cc5_2._state else local_t2p_l354_3cc7795cc5_2.get()
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l359_4d42653e51_15 = _Cell(value_15)
        value_17 = local_t2p_l359_4d42653e51_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "normalizeServiceName", True, True)
        local_t2p_l360_0fb3d2e78f_19 = value_19
        value_21 = local_t2p_l360_0fb3d2e78f_19
        local_t2p_l354_3cc7795cc5_2._value = value_21
        local_t2p_l354_3cc7795cc5_2._state = 0
        value_22 = local_t2p_l360_0fb3d2e78f_19
        value_23 = value_22
        value_24 = value_23
        value_25 = local_t2p_l357_942e417ea2_6
        value_26 = local_t2p_l353_e7ab0aad91_1
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "ctx", True)
        value_28 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_28, "symbols", "symbols", True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "isolate", True)
        value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_27, value_30, True)
        value_32 = local_t2p_l354_3cc7795cc5_2._value if not local_t2p_l354_3cc7795cc5_2._state else local_t2p_l354_3cc7795cc5_2.get()
        value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_31, value_32, True)
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_33, True)
        value_35 = local_t2p_l358_0a0b7adb78_8
        value_36 = local_t2p_l353_e7ab0aad91_1
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "store", True)
        value_38 = local_t2p_l357_942e417ea2_6
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_39, True)
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_40, True)
        value_42 = local_t2p_l358_0a0b7adb78_8
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        value_45 = not (value_44)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_50 = "cannot set property \""
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
            value_52 = local_t2p_l354_3cc7795cc5_2._value if not local_t2p_l354_3cc7795cc5_2._state else local_t2p_l354_3cc7795cc5_2.get()
            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_52, True)
            value_54 = "\" without provide"
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
            value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_53, value_55, True)
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_51, value_56, True)
            value_58 = _Cell(value_57)
            value_59 = _Vector([value_58], 1)
            local_t2p_l361_5f6d7b4964_59 = _Cell(value_59)
            value_61 = local_t2p_l361_5f6d7b4964_59
            value_62 = value_61
            value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_49, value_62, True)
            raise _Thrown("_exception_e18b50ad06c684", value_63, True)
        else:
            pass
        value_64 = local_t2p_l358_0a0b7adb78_8
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "ctx", True)
        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "fiber", True)
        value_68 = local_t2p_l353_e7ab0aad91_1
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "ctx", True)
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_69, "fiber", True)
        value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_67, value_70, True)
        value_72 = not (value_71)
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
        if value_75:
            value_76 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_77 = "cannot set property \""
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
            value_79 = local_t2p_l354_3cc7795cc5_2._value if not local_t2p_l354_3cc7795cc5_2._state else local_t2p_l354_3cc7795cc5_2.get()
            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_79, True)
            value_81 = "\" in multiple fibers"
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
            value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_80, value_82, True)
            value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_78, value_83, True)
            value_85 = _Cell(value_84)
            value_86 = _Vector([value_85], 1)
            local_t2p_l362_879b73cb89_86 = _Cell(value_86)
            value_88 = local_t2p_l362_879b73cb89_86
            value_89 = value_88
            value_90 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_76, value_89, True)
            raise _Thrown("_exception_e18b50ad06c684", value_90, True)
        else:
            pass
        value_91 = local_t2p_l358_0a0b7adb78_8
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
        local_t2p_l363_609a962c3d_92 = value_92
        value_94 = "value"
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        local_t2p_l364_986e6144f4_95 = value_95
        value_97 = local_t2p_l355_f589554cb5_3
        local_t2p_l365_dc11485d25_97 = value_97
        value_99 = local_t2p_l363_609a962c3d_92
        value_100 = local_t2p_l364_986e6144f4_95
        value_101 = local_t2p_l365_dc11485d25_97
        value_102 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_99, value_100, value_101, True, True)
        value_103 = local_t2p_l365_dc11485d25_97
        value_104 = value_103
        value_105 = value_104
        value_106 = True
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
        raise _Return(value_107)
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_108)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0(state, local_t2p_l798_4cfe301086_0, local_t2p_l799_63244c57b8_1, local_t2p_l800_01416cdfca_2, local_t2p_l801_04995216b3_3, local_t2p_l802_ff0ab0d4d6_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0"
    if not _by_value:
        local_t2p_l798_4cfe301086_0 = local_t2p_l798_4cfe301086_0._value if not local_t2p_l798_4cfe301086_0._state else local_t2p_l798_4cfe301086_0.get()
        local_t2p_l799_63244c57b8_1 = local_t2p_l799_63244c57b8_1._value if not local_t2p_l799_63244c57b8_1._state else local_t2p_l799_63244c57b8_1.get()
        local_t2p_l800_01416cdfca_2 = local_t2p_l800_01416cdfca_2._value if not local_t2p_l800_01416cdfca_2._state else local_t2p_l800_01416cdfca_2.get()
        local_t2p_l801_04995216b3_3 = local_t2p_l801_04995216b3_3._value if not local_t2p_l801_04995216b3_3._state else local_t2p_l801_04995216b3_3.get()
        local_t2p_l802_ff0ab0d4d6_4 = local_t2p_l802_ff0ab0d4d6_4._value if not local_t2p_l802_ff0ab0d4d6_4._state else local_t2p_l802_ff0ab0d4d6_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0, unit_486a33170457, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0 = True
    try:
        value_6 = local_t2p_l802_ff0ab0d4d6_4
        value_7 = local_t2p_l802_ff0ab0d4d6_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "@t2:async:18151:18163:arrayPattern", True)
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_8, 1.0, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_9, True)
        value_11 = local_t2p_l802_ff0ab0d4d6_4
        value_12 = local_t2p_l798_4cfe301086_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l799_63244c57b8_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l800_01416cdfca_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l801_04995216b3_3
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture2._value if not capture2._state else capture2.get()
                value_28 = _Cell(value_27)
                value_29 = capture3._value if not capture3._state else capture3.get()
                value_30 = _Cell(value_29)
                return value_20(value_23, value_26, value_28, value_30)
            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438), (state, capture0, capture1, capture2, capture3,))
        value_31 = value_20(value_13, value_15, value_17, value_19)
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528(state, local_t2p_l838_d87e7a1018_0, local_t2p_l839_a396722b54_1, local_t2p_l840_306f836722_2, local_t2p_l841_64d3f155f0_3, local_t2p_l842_6642327029_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528"
    if not _by_value:
        local_t2p_l838_d87e7a1018_0 = local_t2p_l838_d87e7a1018_0._value if not local_t2p_l838_d87e7a1018_0._state else local_t2p_l838_d87e7a1018_0.get()
        local_t2p_l839_a396722b54_1 = local_t2p_l839_a396722b54_1._value if not local_t2p_l839_a396722b54_1._state else local_t2p_l839_a396722b54_1.get()
        local_t2p_l840_306f836722_2 = local_t2p_l840_306f836722_2._value if not local_t2p_l840_306f836722_2._state else local_t2p_l840_306f836722_2.get()
        local_t2p_l841_64d3f155f0_3 = local_t2p_l841_64d3f155f0_3._value if not local_t2p_l841_64d3f155f0_3._state else local_t2p_l841_64d3f155f0_3.get()
        local_t2p_l842_6642327029_4 = local_t2p_l842_6642327029_4._value if not local_t2p_l842_6642327029_4._state else local_t2p_l842_6642327029_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528, unit_a28d0c353178, unit_bfeebae9a157
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528 = True
    try:
        value_6 = local_t2p_l842_6642327029_4
        value_7 = local_t2p_l842_6642327029_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_6, value_8, "entries is not iterable", True)
        value_10 = local_t2p_l842_6642327029_4
        value_11 = local_t2p_l838_d87e7a1018_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l839_a396722b54_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l840_306f836722_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l841_64d3f155f0_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                return value_19(value_22, value_25, value_27, value_29)
            return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_30, True)
        return None
    except _Return as returned:
        return returned.value
