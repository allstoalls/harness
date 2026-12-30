# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c(state, local_t2p_l67_c324e1f797_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c = True
    try:
        value_2 = local_t2p_l67_c324e1f797_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_8d96abbb41 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_8d96abbb41(state, local_t2p_l69_b7c6e616fa_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_8d96abbb41"
    if not _by_value:
        local_t2p_l69_b7c6e616fa_0 = local_t2p_l69_b7c6e616fa_0._value if not local_t2p_l69_b7c6e616fa_0._state else local_t2p_l69_b7c6e616fa_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_8d96abbb41, unit_a28d0c353178, unit_d0dc761b53e7, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_8d96abbb41:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_8 as unit_d0dc761b53e7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_8d96abbb41 = True
    try:
        value_2 = local_t2p_l69_b7c6e616fa_0
        value_3 = local_t2p_l69_b7c6e616fa_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_3, "attempt_2349", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_4, True)
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_5, True)
        local_t2p_l70_df915044d4_6 = value_6
        value_8 = local_t2p_l70_df915044d4_6
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_8, 1.0, True)
        local_t2p_l71_410ee583b3_9 = value_9
        value_11 = local_t2p_l69_b7c6e616fa_0
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_11, "attempt_2349", True)
        value_13 = local_t2p_l71_410ee583b3_9
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_12, value_13, True)
        value_15 = local_t2p_l70_df915044d4_6
        value_16 = value_15
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_16, True)
        value_18 = local_t2p_l69_b7c6e616fa_0
        def value_19():
            def invoke(argument0):
                return unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a(state, _Cell(argument0))
            def clone():
                return value_19()
            return _Function(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a, invoke, clone, state._function_code(unit_d0dc761b53e7.fn_vendor_loader_src_resolve_ts_t2p_async_1_0641c4f43a), (state, ))
        value_20 = value_19()
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_3963aeb18d = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_3963aeb18d(state, local_t2p_l126_a538c967b7_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_3963aeb18d"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_3963aeb18d, unit_6054ff1ac67d, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_3963aeb18d:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_1 as unit_6054ff1ac67d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_3963aeb18d = True
    try:
        value_2 = local_t2p_l126_a538c967b7_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "attempt_2349", "attempt", True, True)
        value_4 = local_t2p_l126_a538c967b7_0
        def value_5():
            def invoke(argument0):
                return unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_1_9c11bc1df4(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_1_9c11bc1df4, invoke, clone, state._function_code(unit_6054ff1ac67d.fn_vendor_loader_src_resolve_ts_t2p_async_1_9c11bc1df4), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85(state, local_t2p_l137_81d478ef98_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85"
    if not _by_value:
        local_t2p_l137_81d478ef98_0 = local_t2p_l137_81d478ef98_0._value if not local_t2p_l137_81d478ef98_0._state else local_t2p_l137_81d478ef98_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85, unit_8cb2786f2d0d, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_65e7f58d85 = True
    try:
        value_2 = local_t2p_l137_81d478ef98_0
        value_3 = local_t2p_l137_81d478ef98_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:2024:2090:equalityLeft", True)
        value_5 = local_t2p_l137_81d478ef98_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_9, True)
        value_11 = local_t2p_l137_81d478ef98_0
        def value_12():
            def invoke(argument0):
                return unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_1_f2cec23d7c(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_1_f2cec23d7c, invoke, clone, state._function_code(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_1_f2cec23d7c), (state, ))
        value_13 = value_12()
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3c0f65e208 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_3c0f65e208(state, local_t2p_l162_8080691cd2_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_3c0f65e208"
    if not _by_value:
        local_t2p_l162_8080691cd2_0 = local_t2p_l162_8080691cd2_0._value if not local_t2p_l162_8080691cd2_0._state else local_t2p_l162_8080691cd2_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3c0f65e208, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3c0f65e208:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3c0f65e208 = True
    try:
        value_2 = local_t2p_l162_8080691cd2_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86 = False
def fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86, unit_b616e768a14c
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86:
        from pcc_node_runtime.runtime.units.runtime_source import import_node24_b858584169 as unit_b616e768a14c
        _linked_fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86 = True
    try:
        value_3 = local_t2p_l171_a234491217_0
        value_4 = local_t2p_l172_329f1406cf_1
        value_5 = unit_b616e768a14c.fn_t2p_rt_import_node24_ts_jsElectronNodeCo_8c658fe48b(state, "vendor/loader/src/resolve.ts", value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972(state, local_t2p_l203_4e0e49947a_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972"
    if not _by_value:
        local_t2p_l203_4e0e49947a_0 = local_t2p_l203_4e0e49947a_0._value if not local_t2p_l203_4e0e49947a_0._state else local_t2p_l203_4e0e49947a_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972, unit_6bc072ded3e4, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_2 as unit_6bc072ded3e4
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_4a67a53972 = True
    try:
        value_2 = local_t2p_l203_4e0e49947a_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_2, True)
        if value_3:
            value_4 = local_t2p_l203_4e0e49947a_0
            def value_5():
                def invoke(argument0):
                    return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_d0213c722d(state, _Cell(argument0))
                def clone():
                    return value_5()
                return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_d0213c722d, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_2_d0213c722d), (state, ))
            value_6 = value_5()
            value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_6, True)
        else:
            value_8 = local_t2p_l203_4e0e49947a_0
            def value_9():
                def invoke(argument0):
                    return unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2(state, _Cell(argument0))
                def clone():
                    return value_9()
                return _Function(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2, invoke, clone, state._function_code(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2), (state, ))
            value_10 = value_9()
            value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4(state, local_t2p_l212_c44a312e45_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4"
    if not _by_value:
        local_t2p_l212_c44a312e45_0 = local_t2p_l212_c44a312e45_0._value if not local_t2p_l212_c44a312e45_0._state else local_t2p_l212_c44a312e45_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4, unit_1a4b5fcdef93, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_5 as unit_1a4b5fcdef93
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_6d7866fdf4 = True
    try:
        value_2 = local_t2p_l212_c44a312e45_0
        value_3 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_3, "default", "fsPromises", True)
        local_t2p_l213_82c75efeee_4 = value_4
        value_6 = local_t2p_l213_82c75efeee_4
        value_7 = "mkdir"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l214_0cab2ba1c0_9 = value_9
        value_11 = local_t2p_l213_82c75efeee_4
        value_12 = local_t2p_l214_0cab2ba1c0_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l215_d22d0faa12_13 = value_13
        value_15 = local_t2p_l215_d22d0faa12_13
        value_16 = local_t2p_l213_82c75efeee_4
        value_17 = local_t2p_l214_0cab2ba1c0_9
        value_18 = local_t2p_l212_c44a312e45_0
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "dir_2794", True)
        value_20 = _Cell(value_19)
        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l216_8c17a7d239_21 = value_21
        value_23 = local_t2p_l216_8c17a7d239_21
        value_24 = True
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "recursive", value_25, True)
        value_27 = local_t2p_l216_8c17a7d239_21
        value_28 = value_27
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_20, value_29], 2)
        local_t2p_l217_b4ca42f6f8_30 = _Cell(value_30)
        value_32 = local_t2p_l217_b4ca42f6f8_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_33, True)
        value_35 = value_34
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_35, True)
        value_37 = local_t2p_l212_c44a312e45_0
        def value_38():
            def invoke(argument0):
                return unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_2_b7692412b6(state, _Cell(argument0))
            def clone():
                return value_38()
            return _Function(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_2_b7692412b6, invoke, clone, state._function_code(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_2_b7692412b6), (state, ))
        value_39 = value_38()
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b(state, local_t2p_l243_ca8ea9adc4_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b"
    if not _by_value:
        local_t2p_l243_ca8ea9adc4_0 = local_t2p_l243_ca8ea9adc4_0._value if not local_t2p_l243_ca8ea9adc4_0._state else local_t2p_l243_ca8ea9adc4_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b = True
    try:
        value_2 = local_t2p_l243_ca8ea9adc4_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value
