# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4 = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_76c319ddd4 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6, unit_0dd3dce74113, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d52fb743b474, unit_d79bc5f7d0bd, unit_f25d3cf476a5
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_6 as unit_0dd3dce74113
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_0 as unit_f25d3cf476a5
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_09382468f6 = True
    try:
        def value_3():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_3()
            return _Function(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6, invoke, clone, state._function_code(unit_f25d3cf476a5.fn_vendor_cordis_src_events_ts_t2p_call_ven_0ed77623c6), (state, ))
        value_4 = value_3()
        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_events_ts:307", "aggregate", 2.0, "", True, True, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l156_cfe87aebb9_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "name_9530", True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l156_cfe87aebb9_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, "errors_9737", True)
        local_t2p_l157_50fb04dc1b_11 = value_11
        value_13 = local_t2p_l157_50fb04dc1b_11
        value_14 = "map"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l158_d72a5b5a82_16 = value_16
        value_18 = local_t2p_l157_50fb04dc1b_11
        value_19 = local_t2p_l158_d72a5b5a82_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l159_6525af1b89_20 = value_20
        value_22 = local_t2p_l159_6525af1b89_20
        value_23 = local_t2p_l157_50fb04dc1b_11
        value_24 = local_t2p_l158_d72a5b5a82_16
        value_25 = local_t2p_l155_a896252f35_0
        value_26 = _Cell(value_25)
        def value_27(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _Cell(value_28)
                return value_27(value_29)
            return _Function(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e, invoke, clone, state._function_code(unit_0dd3dce74113.fn_vendor_cordis_src_events_ts_t2p_call_986_fa7a87b82e), (state, capture0,))
        value_30 = value_27(value_26)
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l160_dba3228c45_33 = _Cell(value_33)
        value_35 = local_t2p_l160_dba3228c45_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_36, True)
        value_38 = value_37
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_9, value_39], 2)
        local_t2p_l161_56399994a4_40 = _Cell(value_40)
        value_42 = local_t2p_l161_56399994a4_40
        value_43 = value_42
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_43, "aggregate", True, True)
        value_45 = local_t2p_l156_cfe87aebb9_1
        value_46 = local_t2p_l155_a896252f35_0
        value_47 = _Cell(value_46)
        def value_48(capture0):
            def invoke(argument1):
                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578(state, capture0, _Cell(argument1))
            def clone():
                value_49 = capture0._value if not capture0._state else capture0.get()
                value_50 = _Cell(value_49)
                return value_48(value_50)
            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_94_f66b800578), (state, capture0,))
        value_51 = value_48(value_47)
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_51, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8(state, local_t2p_l382_eec980ca0d_0, local_t2p_l383_c3ad26a57c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8"
    if not _by_value:
        local_t2p_l382_eec980ca0d_0 = local_t2p_l382_eec980ca0d_0._value if not local_t2p_l382_eec980ca0d_0._state else local_t2p_l382_eec980ca0d_0.get()
        local_t2p_l383_c3ad26a57c_1 = local_t2p_l383_c3ad26a57c_1._value if not local_t2p_l383_c3ad26a57c_1._state else local_t2p_l383_c3ad26a57c_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8, unit_835ed3e487d3, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_9 as unit_835ed3e487d3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_a8b1a8ddf8 = True
    try:
        value_3 = local_t2p_l383_c3ad26a57c_1
        value_4 = local_t2p_l383_c3ad26a57c_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "hooks_11067", value_5, True)
        value_7 = local_t2p_l383_c3ad26a57c_1
        value_8 = local_t2p_l382_eec980ca0d_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45, invoke, clone, state._function_code(unit_835ed3e487d3.fn_vendor_cordis_src_events_ts_t2p_async_11_46916f6a45), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e(state, local_t2p_l402_f15f260e94_0, local_t2p_l403_6b35d8057f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e"
    if not _by_value:
        local_t2p_l402_f15f260e94_0 = local_t2p_l402_f15f260e94_0._value if not local_t2p_l402_f15f260e94_0._state else local_t2p_l402_f15f260e94_0.get()
        local_t2p_l403_6b35d8057f_1 = local_t2p_l403_6b35d8057f_1._value if not local_t2p_l403_6b35d8057f_1._state else local_t2p_l403_6b35d8057f_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e, unit_98b689c1db8d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_dfdf76058e = True
    try:
        value_3 = local_t2p_l403_6b35d8057f_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "thisArg_11058", "thisArg", False, True)
        value_5 = local_t2p_l403_6b35d8057f_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "hooks_11067", "hooks", False, True)
        value_7 = local_t2p_l403_6b35d8057f_1
        value_8 = local_t2p_l402_f15f260e94_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7, invoke, clone, state._function_code(unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_async_11_29e14c73a7), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts__initializat_eea4edd578 = False
def fn_vendor_cordis_src_events_ts__initializat_eea4edd578(state) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts__initializat_eea4edd578"
    global _linked_fn_vendor_cordis_src_events_ts__initializat_eea4edd578, unit_2e5ff991553d, unit_5f1acd6a945c, unit_6c6a998cfa17, unit_d52fb743b474, unit_d8d0bbb06088, unit_f04bce8feb40, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts__initializat_eea4edd578:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_e as unit_6c6a998cfa17
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_f as unit_f04bce8feb40
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts__initializat_eea4edd578 = True
    try:
        value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf(state)
            def clone():
                return value_2()
            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_d_15b9653fcf), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8(state)
            def clone():
                return value_4()
            return _Function(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8, invoke, clone, state._function_code(unit_f04bce8feb40.fn_vendor_cordis_src_events_ts_t2p_module_b_2b46210ae8), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1(state)
            def clone():
                return value_8()
            return _Function(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1, invoke, clone, state._function_code(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_module_e_946b3097f1), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085(state)
            def clone():
                return value_10()
            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_module_i_1e64d0a085), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cordis/src/events.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_0fd6541d4b = True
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
