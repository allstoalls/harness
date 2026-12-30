# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_258aa62972 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_258aa62972(state, local_t2p_l82_620cd159b2_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_258aa62972"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_258aa62972, unit_a28d0c353178, unit_fabee925a72d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_258aa62972:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_7 as unit_fabee925a72d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_258aa62972 = True
    try:
        value_2 = local_t2p_l82_620cd159b2_0
        value_3 = local_t2p_l82_620cd159b2_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee, invoke, clone, state._function_code(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_1_e5b6e124ee), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba(state, local_t2p_l90_7eadb0def4_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba"
    if not _by_value:
        local_t2p_l90_7eadb0def4_0 = local_t2p_l90_7eadb0def4_0._value if not local_t2p_l90_7eadb0def4_0._state else local_t2p_l90_7eadb0def4_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_6054ff1ac67d, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_1 as unit_6054ff1ac67d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba = True
    try:
        value_2 = local_t2p_l90_7eadb0def4_0
        value_3 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_3, "default", "fsPromises", True)
        local_t2p_l91_73f9084c56_4 = value_4
        value_6 = local_t2p_l91_73f9084c56_4
        value_7 = "rm"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l92_887e886a3b_9 = value_9
        value_11 = local_t2p_l91_73f9084c56_4
        value_12 = local_t2p_l92_887e886a3b_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l93_bae8f70828_13 = value_13
        value_15 = local_t2p_l93_bae8f70828_13
        value_16 = local_t2p_l91_73f9084c56_4
        value_17 = local_t2p_l92_887e886a3b_9
        value_18 = local_t2p_l90_7eadb0def4_0
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "temp_2258", True)
        value_20 = _Cell(value_19)
        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l94_457d2acd90_21 = value_21
        value_23 = local_t2p_l94_457d2acd90_21
        value_24 = True
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "force", value_25, True)
        value_27 = local_t2p_l94_457d2acd90_21
        value_28 = value_27
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_20, value_29], 2)
        local_t2p_l95_83189293b8_30 = _Cell(value_30)
        value_32 = local_t2p_l95_83189293b8_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_33, True)
        value_35 = value_34
        local_t2p_l96_15cb31a92e_35 = value_35
        value_37 = local_t2p_l96_15cb31a92e_35
        value_38 = "catch"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
        local_t2p_l97_710aa6b62f_40 = value_40
        value_42 = local_t2p_l96_15cb31a92e_35
        value_43 = local_t2p_l97_710aa6b62f_40
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
        local_t2p_l98_fb80d8a83a_44 = value_44
        value_46 = local_t2p_l98_fb80d8a83a_44
        value_47 = local_t2p_l96_15cb31a92e_35
        value_48 = local_t2p_l97_710aa6b62f_40
        def value_49():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_call_25_7b5a8b5719(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_49()
            return _Function(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_call_25_7b5a8b5719, invoke, clone, state._function_code(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_call_25_7b5a8b5719), (state, ))
        value_50 = value_49()
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_50, True)
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l99_92f082e013_53 = _Cell(value_53)
        value_55 = local_t2p_l99_92f082e013_53
        value_56 = value_55
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_56, True)
        value_58 = value_57
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_58, True)
        value_60 = local_t2p_l90_7eadb0def4_0
        def value_61():
            def invoke(argument0):
                return fn_vendor_loader_src_resolve_ts_t2p_async_1_258aa62972(state, _Cell(argument0))
            def clone():
                return value_61()
            return _Function(fn_vendor_loader_src_resolve_ts_t2p_async_1_258aa62972, invoke, clone, state._function_code(fn_vendor_loader_src_resolve_ts_t2p_async_1_258aa62972), (state, ))
        value_62 = value_61()
        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_60, value_62, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_1a0f7771cf = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_1a0f7771cf(state, local_t2p_l111_90fcc95819_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_1a0f7771cf"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_1a0f7771cf, unit_50f65670d49d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_1a0f7771cf:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_3 as unit_50f65670d49d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_1a0f7771cf = True
    try:
        value_2 = local_t2p_l111_90fcc95819_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "error_2459", "error", True, True)
        value_4 = local_t2p_l111_90fcc95819_0
        def value_5():
            def invoke(argument0):
                return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_713d06ad5a(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_713d06ad5a, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_713d06ad5a), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c6d1aaeba8 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_c6d1aaeba8(state, local_t2p_l139_5521bc3a57_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_c6d1aaeba8"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c6d1aaeba8, unit_09df672743ae, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c6d1aaeba8:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_c6d1aaeba8 = True
    try:
        value_2 = local_t2p_l139_5521bc3a57_0
        value_3 = local_t2p_l139_5521bc3a57_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_2, "@t2:async:2024:2090:equalityLeft", value_4, True)
        value_6 = local_t2p_l139_5521bc3a57_0
        def value_7():
            def invoke(argument0):
                return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f(state, local_t2p_l160_dba3228c45_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f"
    if not _by_value:
        local_t2p_l160_dba3228c45_0 = local_t2p_l160_dba3228c45_0._value if not local_t2p_l160_dba3228c45_0._state else local_t2p_l160_dba3228c45_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f, unit_1a4b5fcdef93, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_5 as unit_1a4b5fcdef93
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f = True
    try:
        value_2 = local_t2p_l160_dba3228c45_0
        value_3 = local_t2p_l160_dba3228c45_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "filename_1842", value_4, True)
        value_6 = local_t2p_l160_dba3228c45_0
        def value_7():
            def invoke(argument0):
                return unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_1_4dfa6c08fa(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_1_4dfa6c08fa, invoke, clone, state._function_code(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_1_4dfa6c08fa), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60(state, local_t2p_l165_e9f40e69ab_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60"
    if not _by_value:
        local_t2p_l165_e9f40e69ab_0 = local_t2p_l165_e9f40e69ab_0._value if not local_t2p_l165_e9f40e69ab_0._state else local_t2p_l165_e9f40e69ab_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60, unit_5301c8d9a58b, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_c as unit_5301c8d9a58b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_089c756d60 = True
    try:
        value_2 = local_t2p_l165_e9f40e69ab_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "@t2:async:3211:3255:head", True)
        local_t2p_l166_17780fbaaa_3 = value_3
        value_5 = local_t2p_l166_17780fbaaa_3
        value_6 = "default"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l167_539316a31d_8 = value_8
        value_10 = local_t2p_l166_17780fbaaa_3
        value_11 = local_t2p_l167_539316a31d_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l168_b0cb593167_12 = value_12
        value_14 = local_t2p_l165_e9f40e69ab_0
        value_15 = local_t2p_l167_539316a31d_8
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, "@t2:async:3255:3263:property", value_15, True)
        value_17 = local_t2p_l165_e9f40e69ab_0
        value_18 = local_t2p_l168_b0cb593167_12
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_17, "@t2:async:3255:3263:result", value_18, True)
        value_20 = local_t2p_l165_e9f40e69ab_0
        def value_21():
            def invoke(argument0):
                return unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_754b430e85(state, _Cell(argument0))
            def clone():
                return value_21()
            return _Function(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_754b430e85, invoke, clone, state._function_code(unit_5301c8d9a58b.fn_vendor_loader_src_resolve_ts_t2p_async_2_754b430e85), (state, ))
        value_22 = value_21()
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_1d9a33ad65 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_1d9a33ad65(state, local_t2p_l229_5aaa784563_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_1d9a33ad65"
    if not _by_value:
        local_t2p_l229_5aaa784563_0 = local_t2p_l229_5aaa784563_0._value if not local_t2p_l229_5aaa784563_0._state else local_t2p_l229_5aaa784563_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_1d9a33ad65, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_1d9a33ad65:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_1d9a33ad65 = True
    try:
        value_2 = local_t2p_l229_5aaa784563_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf(state, local_t2p_l231_a364d5672e_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf"
    if not _by_value:
        local_t2p_l231_a364d5672e_0 = local_t2p_l231_a364d5672e_0._value if not local_t2p_l231_a364d5672e_0._state else local_t2p_l231_a364d5672e_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf, unit_1353e05fb7b6, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_e as unit_1353e05fb7b6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf = True
    try:
        value_2 = local_t2p_l231_a364d5672e_0
        value_3 = local_t2p_l231_a364d5672e_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "resolve_3702", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l231_a364d5672e_0
        def value_7():
            def invoke(argument0):
                return unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533, invoke, clone, state._function_code(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4(state, local_t2p_l233_e0ea624ee3_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4"
    if not _by_value:
        local_t2p_l233_e0ea624ee3_0 = local_t2p_l233_e0ea624ee3_0._value if not local_t2p_l233_e0ea624ee3_0._state else local_t2p_l233_e0ea624ee3_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4, unit_a28d0c353178, unit_a3f5c78ce292, unit_bc0d81d1db26
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_4 as unit_bc0d81d1db26
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4 = True
    try:
        value_2 = local_t2p_l233_e0ea624ee3_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l233_e0ea624ee3_0
            def value_6():
                def invoke(argument0):
                    return unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571, invoke, clone, state._function_code(unit_bc0d81d1db26.fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l233_e0ea624ee3_0
            def value_10():
                def invoke(argument0):
                    return fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf, invoke, clone, state._function_code(fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_9be520c21c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_9be520c21c(state, local_t2p_l246_0cb76d6b74_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_9be520c21c"
    if not _by_value:
        local_t2p_l246_0cb76d6b74_0 = local_t2p_l246_0cb76d6b74_0._value if not local_t2p_l246_0cb76d6b74_0._state else local_t2p_l246_0cb76d6b74_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_9be520c21c, unit_a28d0c353178, unit_d0dc761b53e7
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_9be520c21c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_8 as unit_d0dc761b53e7
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_9be520c21c = True
    try:
        value_2 = local_t2p_l246_0cb76d6b74_0
        value_3 = local_t2p_l246_0cb76d6b74_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "scope_3643", value_4, True)
        value_6 = local_t2p_l246_0cb76d6b74_0
        def value_7():
            def invoke(argument0):
                return unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef, invoke, clone, state._function_code(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_3_c8b9f7a1ef), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_e5f3430c74 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_e5f3430c74(state, local_t2p_l254_9eb1c5a67d_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_e5f3430c74"
    if not _by_value:
        local_t2p_l254_9eb1c5a67d_0 = local_t2p_l254_9eb1c5a67d_0._value if not local_t2p_l254_9eb1c5a67d_0._state else local_t2p_l254_9eb1c5a67d_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_e5f3430c74, unit_8cb2786f2d0d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_e5f3430c74:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_e5f3430c74 = True
    try:
        value_2 = local_t2p_l254_9eb1c5a67d_0
        value_3 = local_t2p_l254_9eb1c5a67d_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "baseUrl_3604", value_4, True)
        value_6 = local_t2p_l254_9eb1c5a67d_0
        def value_7():
            def invoke(argument0):
                return unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_3_97483bc73a(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_3_97483bc73a, invoke, clone, state._function_code(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_3_97483bc73a), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_module__874985e93a = False
def fn_vendor_loader_src_resolve_ts_t2p_module__874985e93a(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__874985e93a"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__874985e93a, unit_18fc1bd940ca
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__874985e93a:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__874985e93a = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
