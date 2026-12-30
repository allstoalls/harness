# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed(state, local_t2p_l114_c1b047f1d0_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_0 = local_t2p_l114_c1b047f1d0_0._value if not local_t2p_l114_c1b047f1d0_0._state else local_t2p_l114_c1b047f1d0_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed, unit_50f65670d49d, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_3 as unit_50f65670d49d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_56862676ed = True
    try:
        value_2 = local_t2p_l114_c1b047f1d0_0
        value_3 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_3, "default", "fsPromises", True)
        local_t2p_l115_7d3eede67d_4 = value_4
        value_6 = local_t2p_l115_7d3eede67d_4
        value_7 = "rename"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l116_1b5eaeac14_9 = value_9
        value_11 = local_t2p_l115_7d3eede67d_4
        value_12 = local_t2p_l116_1b5eaeac14_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l117_eddef7ff3e_13 = value_13
        value_15 = local_t2p_l117_eddef7ff3e_13
        value_16 = local_t2p_l115_7d3eede67d_4
        value_17 = local_t2p_l116_1b5eaeac14_9
        value_18 = local_t2p_l114_c1b047f1d0_0
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "temp_2258", True)
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l114_c1b047f1d0_0
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_21, "filename_1842", True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_20, value_23], 2)
        local_t2p_l118_0f6ac37989_24 = _Cell(value_24)
        value_26 = local_t2p_l118_0f6ac37989_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_27, True)
        value_29 = value_28
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_29, True)
        value_31 = local_t2p_l114_c1b047f1d0_0
        def value_32():
            def invoke(argument0):
                return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12(state, _Cell(argument0))
            def clone():
                return value_32()
            return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_0c94747d12), (state, ))
        value_33 = value_32()
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_33, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1(state, local_t2p_l121_e79894b9e9_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1 = True
    try:
        value_2 = local_t2p_l121_e79894b9e9_0
        def value_3():
            def invoke(argument0):
                return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_829ee6d973(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_829ee6d973, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_829ee6d973), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc(state, local_t2p_l138_ca7e7b6362_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ed203ec1fc = True
    try:
        value_2 = local_t2p_l138_ca7e7b6362_0
        value_3 = local_t2p_l138_ca7e7b6362_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "content_1860", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l138_ca7e7b6362_0
        def value_7():
            def invoke(argument0):
                return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c(state, local_t2p_l161_56399994a4_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c"
    if not _by_value:
        local_t2p_l161_56399994a4_0 = local_t2p_l161_56399994a4_0._value if not local_t2p_l161_56399994a4_0._state else local_t2p_l161_56399994a4_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c, unit_46acd96066bc, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_e03b0d5e4c = True
    try:
        value_2 = local_t2p_l161_56399994a4_0
        value_3 = local_t2p_l161_56399994a4_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:1842:1858:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l161_56399994a4_0
        def value_7():
            def invoke(argument0):
                return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_95d11d389f), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2(state, local_t2p_l175_9a4619eb6b_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8a72981b8541, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_6 as unit_8a72981b8541
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2 = True
    try:
        value_2 = local_t2p_l175_9a4619eb6b_0
        value_3 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_3, "default", "url", True)
        local_t2p_l176_e12fe5541c_4 = value_4
        value_6 = local_t2p_l176_e12fe5541c_4
        value_7 = "pathToFileURL"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l177_6943ff4e80_9 = value_9
        value_11 = local_t2p_l176_e12fe5541c_4
        value_12 = local_t2p_l177_6943ff4e80_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l178_3fae759af4_13 = value_13
        value_15 = local_t2p_l178_3fae759af4_13
        value_16 = local_t2p_l176_e12fe5541c_4
        value_17 = local_t2p_l177_6943ff4e80_9
        value_18 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_18, "default", "path", True)
        local_t2p_l179_3f91bb9e57_19 = value_19
        value_21 = local_t2p_l179_3f91bb9e57_19
        value_22 = "join"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l180_1b5db7117d_24 = value_24
        value_26 = local_t2p_l179_3f91bb9e57_19
        value_27 = local_t2p_l180_1b5db7117d_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l181_d33c509333_28 = value_28
        value_30 = local_t2p_l181_d33c509333_28
        value_31 = local_t2p_l179_3f91bb9e57_19
        value_32 = local_t2p_l180_1b5db7117d_24
        value_33 = local_t2p_l175_9a4619eb6b_0
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_33, "dir_2794", True)
        value_35 = _Cell(value_34)
        value_36 = "resolve.mjs"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_35, value_38], 2)
        local_t2p_l182_cadb927072_39 = _Cell(value_39)
        value_41 = local_t2p_l182_cadb927072_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_42, True)
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l183_c8ce4b4dfb_46 = _Cell(value_46)
        value_48 = local_t2p_l183_c8ce4b4dfb_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_49, True)
        value_51 = value_50
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "href", True)
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_52, True)
        value_54 = local_t2p_l175_9a4619eb6b_0
        def value_55():
            def invoke(argument0):
                return unit_8a72981b8541.fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826(state, _Cell(argument0))
            def clone():
                return value_55()
            return _Function(unit_8a72981b8541.fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826, invoke, clone, state._function_code(unit_8a72981b8541.fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826), (state, ))
        value_56 = value_55()
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_54, value_56, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c(state, local_t2p_l197_205f8a75d2_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c"
    if not _by_value:
        local_t2p_l197_205f8a75d2_0 = local_t2p_l197_205f8a75d2_0._value if not local_t2p_l197_205f8a75d2_0._state else local_t2p_l197_205f8a75d2_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c, unit_a28d0c353178, unit_fabee925a72d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_7 as unit_fabee925a72d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c = True
    try:
        value_2 = local_t2p_l197_205f8a75d2_0
        value_3 = local_t2p_l197_205f8a75d2_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "name_2905", value_4, True)
        value_6 = local_t2p_l197_205f8a75d2_0
        def value_7():
            def invoke(argument0):
                return unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee, invoke, clone, state._function_code(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_b7618f8fee), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713(state, local_t2p_l198_da5bf2b888_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713"
    if not _by_value:
        local_t2p_l198_da5bf2b888_0 = local_t2p_l198_da5bf2b888_0._value if not local_t2p_l198_da5bf2b888_0._state else local_t2p_l198_da5bf2b888_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713 = True
    try:
        value_2 = local_t2p_l198_da5bf2b888_0
        value_3 = local_t2p_l198_da5bf2b888_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:2904:2919:arrayPattern", True)
        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_4, 0.0, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_5, True)
        value_7 = local_t2p_l198_da5bf2b888_0
        def value_8():
            def invoke(argument0):
                return fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c(state, _Cell(argument0))
            def clone():
                return value_8()
            return _Function(fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c, invoke, clone, state._function_code(fn_vendor_loader_src_resolve_ts_t2p_async_2_81c522211c), (state, ))
        value_9 = value_8()
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6(state, local_t2p_l204_5d2babe075_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b2c4c0b9b6 = True
    try:
        value_2 = local_t2p_l204_5d2babe075_0
        value_3 = local_t2p_l204_5d2babe075_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_2, value_4, "", True)
        value_6 = local_t2p_l204_5d2babe075_0
        def value_7():
            def invoke(argument0):
                return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c(state, local_t2p_l210_0f00f135c2_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c"
    if not _by_value:
        local_t2p_l210_0f00f135c2_0 = local_t2p_l210_0f00f135c2_0._value if not local_t2p_l210_0f00f135c2_0._state else local_t2p_l210_0f00f135c2_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c, unit_8cb2786f2d0d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c = True
    try:
        value_2 = local_t2p_l210_0f00f135c2_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "name_2905", "name", False, True)
        value_4 = local_t2p_l210_0f00f135c2_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "content_2911", "content", False, True)
        value_6 = local_t2p_l210_0f00f135c2_0
        def value_7():
            def invoke(argument0):
                return unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b, invoke, clone, state._function_code(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_9435c1f05b), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611(state, local_t2p_l218_d0778f7314_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611"
    if not _by_value:
        local_t2p_l218_d0778f7314_0 = local_t2p_l218_d0778f7314_0._value if not local_t2p_l218_d0778f7314_0._state else local_t2p_l218_d0778f7314_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_5c332f0611 = True
    try:
        value_2 = local_t2p_l218_d0778f7314_0
        def value_3():
            def invoke(argument0):
                return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0(state, local_t2p_l220_e44eb8cb0e_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_0 = local_t2p_l220_e44eb8cb0e_0._value if not local_t2p_l220_e44eb8cb0e_0._state else local_t2p_l220_e44eb8cb0e_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0, unit_6054ff1ac67d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_1 as unit_6054ff1ac67d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_75726288f0 = True
    try:
        value_2 = local_t2p_l220_e44eb8cb0e_0
        value_3 = local_t2p_l220_e44eb8cb0e_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "dir_2794", value_4, True)
        value_6 = local_t2p_l220_e44eb8cb0e_0
        def value_7():
            def invoke(argument0):
                return unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324, invoke, clone, state._function_code(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_2_c221e57324), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8(state, local_t2p_l228_6a7fb1bc94_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8"
    if not _by_value:
        local_t2p_l228_6a7fb1bc94_0 = local_t2p_l228_6a7fb1bc94_0._value if not local_t2p_l228_6a7fb1bc94_0._state else local_t2p_l228_6a7fb1bc94_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7329463f8 = True
    try:
        value_2 = local_t2p_l228_6a7fb1bc94_0
        value_3 = local_t2p_l228_6a7fb1bc94_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:2739:2752:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l228_6a7fb1bc94_0
        def value_7():
            def invoke(argument0):
                return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_3b7dd6596f(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_3b7dd6596f, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_3b7dd6596f), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b = False
def fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b"
    global _linked_fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_RENAME_RETR_7edc68187b = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "RENAME_RETRIES", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
