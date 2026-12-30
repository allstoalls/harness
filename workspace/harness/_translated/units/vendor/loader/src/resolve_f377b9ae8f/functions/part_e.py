# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5 = False
def fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5, unit_18fc1bd940ca, unit_1a4b5fcdef93, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_5 as unit_1a4b5fcdef93
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_resolve_ts_t2p_module__5afd178ca5 = True
    try:
        value_1 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319(state)
            def clone():
                return value_2()
            return _Function(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319, invoke, clone, state._function_code(unit_1a4b5fcdef93.fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "createResolve", value_1, "createResolve_3590", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l61_2f58a2b6a6_6 = _Cell(value_6)
        value_8 = local_t2p_l61_2f58a2b6a6_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2(state, local_t2p_l100_b145b592de_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2"
    if not _by_value:
        local_t2p_l100_b145b592de_0 = local_t2p_l100_b145b592de_0._value if not local_t2p_l100_b145b592de_0._state else local_t2p_l100_b145b592de_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2, unit_46acd96066bc, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2 = True
    try:
        value_2 = local_t2p_l100_b145b592de_0
        def value_3():
            def invoke(argument0):
                return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_1_5aa1bab1ba), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063 = False
def fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2, local_t2p_l147_f90dc91665_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063"
    if not _by_value:
        local_t2p_l144_afba9a0f90_0 = local_t2p_l144_afba9a0f90_0._value if not local_t2p_l144_afba9a0f90_0._state else local_t2p_l144_afba9a0f90_0.get()
        local_t2p_l145_0cd52f4c23_1 = local_t2p_l145_0cd52f4c23_1._value if not local_t2p_l145_0cd52f4c23_1._state else local_t2p_l145_0cd52f4c23_1.get()
        local_t2p_l147_f90dc91665_3 = local_t2p_l147_f90dc91665_3._value if not local_t2p_l147_f90dc91665_3._state else local_t2p_l147_f90dc91665_3.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063, unit_8cb2786f2d0d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_call_20_d7f32cc063 = True
    try:
        value_5 = local_t2p_l147_f90dc91665_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l144_afba9a0f90_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l145_0cd52f4c23_1
        value_10 = _Cell(value_9)
        value_11 = unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_fn_2074_ff74105a1c(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533(state, local_t2p_l230_8e22a7c75d_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533"
    if not _by_value:
        local_t2p_l230_8e22a7c75d_0 = local_t2p_l230_8e22a7c75d_0._value if not local_t2p_l230_8e22a7c75d_0._state else local_t2p_l230_8e22a7c75d_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_cf5c445533 = True
    try:
        value_2 = local_t2p_l230_8e22a7c75d_0
        value_3 = local_t2p_l230_8e22a7c75d_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2 = False
def fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2"
    if not _by_value:
        local_t2p_l247_8ba40fafca_0 = local_t2p_l247_8ba40fafca_0._value if not local_t2p_l247_8ba40fafca_0._state else local_t2p_l247_8ba40fafca_0.get()
        local_t2p_l248_babe08786a_1 = local_t2p_l248_babe08786a_1._value if not local_t2p_l248_babe08786a_1._state else local_t2p_l248_babe08786a_1.get()
        local_t2p_l250_56655f14ae_3 = local_t2p_l250_56655f14ae_3._value if not local_t2p_l250_56655f14ae_3._state else local_t2p_l250_56655f14ae_3.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2, unit_51fda80c043a, unit_8cb2786f2d0d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_74ad57b5f2 = True
    try:
        value_5 = local_t2p_l248_babe08786a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l250_56655f14ae_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l247_8ba40fafca_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l250_56655f14ae_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_resolveScop_446ab55832(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
