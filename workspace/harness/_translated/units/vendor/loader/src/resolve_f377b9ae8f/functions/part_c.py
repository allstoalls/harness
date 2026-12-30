# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ac837d09c4 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_ac837d09c4(state, local_t2p_l73_0c46b7f83c_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_ac837d09c4"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_0 = local_t2p_l73_0c46b7f83c_0._value if not local_t2p_l73_0c46b7f83c_0._state else local_t2p_l73_0c46b7f83c_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ac837d09c4, unit_6054ff1ac67d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ac837d09c4:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_1 as unit_6054ff1ac67d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_ac837d09c4 = True
    try:
        value_2 = local_t2p_l73_0c46b7f83c_0
        value_3 = local_t2p_l73_0c46b7f83c_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_1_c889248f84(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_1_c889248f84, invoke, clone, state._function_code(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_1_c889248f84), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_fn_2598_fb4f2a6c13 = False
def fn_vendor_loader_src_resolve_ts_t2p_fn_2598_fb4f2a6c13(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_fn_2598_fb4f2a6c13"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_fn_2598_fb4f2a6c13, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_fn_2598_fb4f2a6c13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_fn_2598_fb4f2a6c13 = True
    _leaf_result = None
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_4
    return _leaf_result

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4d22ceb62e = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_4d22ceb62e(state, local_t2p_l127_ca7e0756c7_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_4d22ceb62e"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4d22ceb62e, unit_8bf36bae8f24, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4d22ceb62e:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4d22ceb62e = True
    try:
        value_2 = local_t2p_l127_ca7e0756c7_0
        value_3 = local_t2p_l127_ca7e0756c7_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_3963aeb18d(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_3963aeb18d, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_3963aeb18d), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_5ece0ae631 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_5ece0ae631(state, local_t2p_l134_a802cd0be7_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_5ece0ae631"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_5ece0ae631, unit_50f65670d49d, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_5ece0ae631:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_3 as unit_50f65670d49d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_5ece0ae631 = True
    try:
        value_2 = local_t2p_l134_a802cd0be7_0
        value_3 = ""
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = local_t2p_l134_a802cd0be7_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "filename_1842", True)
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_6, True)
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_4, value_7, True)
        value_9 = "."
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "process", True, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "pid", True)
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_12, True)
        value_14 = ""
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_13, value_15, True)
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_10, value_16, True)
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_8, value_17, True)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_18, True)
        value_20 = local_t2p_l134_a802cd0be7_0
        def value_21():
            def invoke(argument0):
                return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_c7de6c8ea0(state, _Cell(argument0))
            def clone():
                return value_21()
            return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_c7de6c8ea0, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_1_c7de6c8ea0), (state, ))
        value_22 = value_21()
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_570ad439ed = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_570ad439ed(state, local_t2p_l135_096085a258_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_570ad439ed"
    if not _by_value:
        local_t2p_l135_096085a258_0 = local_t2p_l135_096085a258_0._value if not local_t2p_l135_096085a258_0._state else local_t2p_l135_096085a258_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_570ad439ed, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_570ad439ed:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_570ad439ed = True
    try:
        value_2 = local_t2p_l135_096085a258_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_2f76239206 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_2f76239206(state, local_t2p_l140_e536a2cffc_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_2f76239206"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_2f76239206, unit_46acd96066bc, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_2f76239206:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_2f76239206 = True
    try:
        value_2 = local_t2p_l140_e536a2cffc_0
        value_3 = local_t2p_l140_e536a2cffc_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_c6d1aaeba8(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_c6d1aaeba8, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_c6d1aaeba8), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_dcd087eb30 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_dcd087eb30(state, local_t2p_l157_50fb04dc1b_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_dcd087eb30"
    if not _by_value:
        local_t2p_l157_50fb04dc1b_0 = local_t2p_l157_50fb04dc1b_0._value if not local_t2p_l157_50fb04dc1b_0._state else local_t2p_l157_50fb04dc1b_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_dcd087eb30, unit_a28d0c353178, unit_c6d0a8d45985
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_dcd087eb30:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_f as unit_c6d0a8d45985
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_dcd087eb30 = True
    try:
        value_2 = local_t2p_l157_50fb04dc1b_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "temp_2258", "temp", False, True)
        value_4 = local_t2p_l157_50fb04dc1b_0
        def value_5():
            def invoke(argument0):
                return unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_1_0cfd1af65e(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_1_0cfd1af65e, invoke, clone, state._function_code(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_t2p_async_1_0cfd1af65e), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_754b430e85 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_754b430e85(state, local_t2p_l164_eedf7b2887_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_754b430e85"
    if not _by_value:
        local_t2p_l164_eedf7b2887_0 = local_t2p_l164_eedf7b2887_0._value if not local_t2p_l164_eedf7b2887_0._state else local_t2p_l164_eedf7b2887_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_754b430e85, unit_50f65670d49d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_754b430e85:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_3 as unit_50f65670d49d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_754b430e85 = True
    try:
        value_2 = local_t2p_l164_eedf7b2887_0
        value_3 = local_t2p_l164_eedf7b2887_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:3255:3263:result", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l164_eedf7b2887_0
        def value_7():
            def invoke(argument0):
                return unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_2_26e2eb31f8(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_2_26e2eb31f8, invoke, clone, state._function_code(unit_50f65670d49d.fn_vendor_loader_src_resolve_ts_t2p_async_2_26e2eb31f8), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b1f7ecfbd4 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_b1f7ecfbd4(state, local_t2p_l188_42f5e9db0d_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_b1f7ecfbd4"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b1f7ecfbd4, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_7dcb9486d749, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fabee925a72d, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b1f7ecfbd4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_7 as unit_fabee925a72d
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b1f7ecfbd4 = True
    try:
        value_2 = local_t2p_l188_42f5e9db0d_0
        def value_3():
            def invoke(argument0, argument1):
                return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_write_1836__bd3a5079ac(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_write_1836__bd3a5079ac, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_write_1836__bd3a5079ac), (state, ))
        value_4 = value_3()
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2(state, "vendor_loader_src_resolve_ts:1836", "write", 2.0, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, "default", "path", True)
        local_t2p_l189_8a5c294126_8 = value_8
        value_10 = local_t2p_l189_8a5c294126_8
        value_11 = "join"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l190_f685e4f0ec_13 = value_13
        value_15 = local_t2p_l189_8a5c294126_8
        value_16 = local_t2p_l190_f685e4f0ec_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l191_cb775d94fb_17 = value_17
        value_19 = local_t2p_l191_cb775d94fb_17
        value_20 = local_t2p_l189_8a5c294126_8
        value_21 = local_t2p_l190_f685e4f0ec_13
        value_22 = local_t2p_l188_42f5e9db0d_0
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "dir_2794", True)
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l188_42f5e9db0d_0
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_25, "name_2905", True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_24, value_27], 2)
        local_t2p_l192_b4c235048b_28 = _Cell(value_28)
        value_30 = local_t2p_l192_b4c235048b_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_31, True)
        value_33 = value_32
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l188_42f5e9db0d_0
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_35, "content_2911", True)
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_34, value_37], 2)
        local_t2p_l193_447a231ebb_38 = _Cell(value_38)
        value_40 = local_t2p_l193_447a231ebb_38
        value_41 = value_40
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_41, "write", True, True)
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_42, True)
        value_44 = local_t2p_l188_42f5e9db0d_0
        def value_45():
            def invoke(argument0):
                return unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74(state, _Cell(argument0))
            def clone():
                return value_45()
            return _Function(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74, invoke, clone, state._function_code(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_a120b63c74), (state, ))
        value_46 = value_45()
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_46, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218(state, local_t2p_l195_c327a541d6_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218"
    if not _by_value:
        local_t2p_l195_c327a541d6_0 = local_t2p_l195_c327a541d6_0._value if not local_t2p_l195_c327a541d6_0._state else local_t2p_l195_c327a541d6_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_85b4da5218 = True
    try:
        value_2 = local_t2p_l195_c327a541d6_0
        value_3 = local_t2p_l195_c327a541d6_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "content_2911", value_4, True)
        value_6 = local_t2p_l195_c327a541d6_0
        def value_7():
            def invoke(argument0):
                return fn_vendor_loader_src_resolve_ts_t2p_async_2_962d58eb63(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_vendor_loader_src_resolve_ts_t2p_async_2_962d58eb63, invoke, clone, state._function_code(fn_vendor_loader_src_resolve_ts_t2p_async_2_962d58eb63), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_962d58eb63 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_962d58eb63(state, local_t2p_l199_7c77063e68_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_962d58eb63"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_962d58eb63, unit_73e301235121, unit_8cb2786f2d0d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_962d58eb63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_962d58eb63 = True
    try:
        value_2 = local_t2p_l199_7c77063e68_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_2, "@t2:async:2904:2919:arrayPattern", True)
        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_3, 2.0, True)
        value_5 = local_t2p_l199_7c77063e68_0
        def value_6():
            def invoke(argument0):
                return unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_292e2fae7b(state, _Cell(argument0))
            def clone():
                return value_6()
            return _Function(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_292e2fae7b, invoke, clone, state._function_code(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_292e2fae7b), (state, ))
        value_7 = value_6()
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_5, value_7, 2.0, True)
        return None
    except _Return as returned:
        return returned.value
