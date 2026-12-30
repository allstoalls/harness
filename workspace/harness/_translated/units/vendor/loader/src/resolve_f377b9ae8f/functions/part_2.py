# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b(state, local_t2p_l122_6062ad4e09_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b, unit_09df672743ae, unit_8bf36bae8f24, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4c2925b99b = True
    try:
        value_2 = local_t2p_l122_6062ad4e09_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l122_6062ad4e09_0
            def value_6():
                def invoke(argument0):
                    return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_1_e2370c46e1), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l122_6062ad4e09_0
            def value_10():
                def invoke(argument0):
                    return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_1_d933ee9f6c), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2(state, local_t2p_l173_06567c6827_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2"
    if not _by_value:
        local_t2p_l173_06567c6827_0 = local_t2p_l173_06567c6827_0._value if not local_t2p_l173_06567c6827_0._state else local_t2p_l173_06567c6827_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2, unit_083d643c8e34, unit_1a4b5fcdef93, unit_8bf36bae8f24, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2:
        from pcc_js.runtime.units.runtime_source import source_import_4de96d46a3 as unit_083d643c8e34
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_5 as unit_1a4b5fcdef93
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2 = True
    try:
        value_2 = local_t2p_l173_06567c6827_0
        value_3 = local_t2p_l173_06567c6827_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "helperUrl_3136", True)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_6():
            def invoke(argument0, argument1):
                return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_6()
            return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_import__18c0a11e86), (state, ))
        value_7 = value_6()
        value_8 = unit_083d643c8e34.fn_t2p_rt_import_ts_jsImportCall_1378____2fb38db9d4(state, value_4, value_5, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_8, True)
        value_10 = local_t2p_l173_06567c6827_0
        def value_11():
            def invoke(argument0):
                return unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658(state, _Cell(argument0))
            def clone():
                return value_11()
            return _Function(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658, invoke, clone, state._function_code(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658), (state, ))
        value_12 = value_11()
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2(state, local_t2p_l184_b59a86a168_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2"
    if not _by_value:
        local_t2p_l184_b59a86a168_0 = local_t2p_l184_b59a86a168_0._value if not local_t2p_l184_b59a86a168_0._state else local_t2p_l184_b59a86a168_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2, unit_09df672743ae, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_2c5ca77eb2 = True
    try:
        value_2 = local_t2p_l184_b59a86a168_0
        def value_3():
            def invoke(argument0):
                return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_53b18e54b2), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_2, value_4, 0.0, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e(state, local_t2p_l244_a1c0e986e2_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e"
    if not _by_value:
        local_t2p_l244_a1c0e986e2_0 = local_t2p_l244_a1c0e986e2_0._value if not local_t2p_l244_a1c0e986e2_0._state else local_t2p_l244_a1c0e986e2_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e, unit_8bf36bae8f24, unit_8cb2786f2d0d, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_b as unit_8bf36bae8f24
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_c357e23b6e = True
    try:
        value_2 = local_t2p_l244_a1c0e986e2_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l244_a1c0e986e2_0
            def value_6():
                def invoke(argument0):
                    return unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b, invoke, clone, state._function_code(unit_8bf36bae8f24.fn_vendor_loader_src_resolve_ts_t2p_async_3_75ed95f05b), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l244_a1c0e986e2_0
            def value_10():
                def invoke(argument0):
                    return unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7, invoke, clone, state._function_code(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_3_2521c91bd7), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value
