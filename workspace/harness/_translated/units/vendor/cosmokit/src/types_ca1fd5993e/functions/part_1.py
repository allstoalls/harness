# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2661_0c1630d9f1 = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_2661_0c1630d9f1(state, local_t2p_l250_56655f14ae_0, local_t2p_l251_ee109d0e5e_1, local_t2p_l252_8ef0626be3_2, local_t2p_l253_976a7ba71d_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_2661_0c1630d9f1"
    if not _by_value:
        local_t2p_l253_976a7ba71d_3 = local_t2p_l253_976a7ba71d_3._value if not local_t2p_l253_976a7ba71d_3._state else local_t2p_l253_976a7ba71d_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2661_0c1630d9f1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2661_0c1630d9f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2661_0c1630d9f1 = True
    try:
        value_5 = local_t2p_l253_976a7ba71d_3
        local_t2p_l254_9eb1c5a67d_5 = value_5
        value_7 = local_t2p_l254_9eb1c5a67d_5
        value_8 = "toString"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l255_f3b5395029_10 = value_10
        value_12 = local_t2p_l254_9eb1c5a67d_5
        value_13 = local_t2p_l255_f3b5395029_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l256_f6bd75e590_14 = value_14
        value_16 = local_t2p_l256_f6bd75e590_14
        value_17 = local_t2p_l254_9eb1c5a67d_5
        value_18 = local_t2p_l255_f3b5395029_10
        value_19 = 16.0
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l257_5f50f1db47_22 = _Cell(value_22)
        value_24 = local_t2p_l257_5f50f1db47_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        local_t2p_l258_e93f55970c_27 = value_27
        value_29 = local_t2p_l258_e93f55970c_27
        value_30 = "padStart"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l259_a965fa378c_32 = value_32
        value_34 = local_t2p_l258_e93f55970c_27
        value_35 = local_t2p_l259_a965fa378c_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l260_14554628c3_36 = value_36
        value_38 = local_t2p_l260_14554628c3_36
        value_39 = local_t2p_l258_e93f55970c_27
        value_40 = local_t2p_l259_a965fa378c_32
        value_41 = 2.0
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
        value_43 = _Cell(value_42)
        value_44 = "0"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_43, value_46], 2)
        local_t2p_l261_2cf8e99793_47 = _Cell(value_47)
        value_49 = local_t2p_l261_2cf8e99793_47
        value_50 = value_49
        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_50, True)
        value_52 = value_51
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6288_491654c63b = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_6288_491654c63b(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, local_t2p_l409_9f61996219_3, local_t2p_l410_988862de5b_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_6288_491654c63b"
    if not _by_value:
        local_t2p_l409_9f61996219_3 = local_t2p_l409_9f61996219_3._value if not local_t2p_l409_9f61996219_3._state else local_t2p_l409_9f61996219_3.get()
        local_t2p_l410_988862de5b_4 = local_t2p_l410_988862de5b_4._value if not local_t2p_l410_988862de5b_4._state else local_t2p_l410_988862de5b_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6288_491654c63b, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6288_491654c63b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6288_491654c63b = True
    try:
        value_6 = local_t2p_l409_9f61996219_3
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "href", True)
        value_8 = local_t2p_l410_988862de5b_4
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "href", True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__6a00e96c54 = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__6a00e96c54(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__6a00e96c54"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__6a00e96c54, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__6a00e96c54:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__6a00e96c54 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_types_ts_Binary_1319_f32c0eee78
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_types_ts__initializa_de681e938d = False
def fn_vendor_cosmokit_src_types_ts__initializa_de681e938d(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_types_ts__initializa_de681e938d"
    global _linked_fn_vendor_cosmokit_src_types_ts__initializa_de681e938d, unit_5f1acd6a945c, unit_609d2319c44d, unit_9ea9b0295fab, unit_cf49a410868e, unit_d8d0bbb06088, unit_e7971e324c9e, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts__initializa_de681e938d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_7 as unit_609d2319c44d
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_f as unit_9ea9b0295fab
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_e as unit_cf49a410868e
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts__initializa_de681e938d = True
    try:
        value_1 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_module__beee408a80(state)
            def clone():
                return value_2()
            return _Function(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_module__beee408a80, invoke, clone, state._function_code(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_module__beee408a80), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_9ea9b0295fab.fn_vendor_cosmokit_src_types_ts_t2p_module__abd34a97d9(state)
            def clone():
                return value_4()
            return _Function(unit_9ea9b0295fab.fn_vendor_cosmokit_src_types_ts_t2p_module__abd34a97d9, invoke, clone, state._function_code(unit_9ea9b0295fab.fn_vendor_cosmokit_src_types_ts_t2p_module__abd34a97d9), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_module__e239929b54(state)
            def clone():
                return value_8()
            return _Function(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_module__e239929b54, invoke, clone, state._function_code(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_module__e239929b54), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_module__28096d2844(state)
            def clone():
                return value_10()
            return _Function(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_module__28096d2844, invoke, clone, state._function_code(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_module__28096d2844), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cosmokit/src/types.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_module__dd37c65185 = False
def fn_vendor_cosmokit_src_types_ts_t2p_module__dd37c65185(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_module__dd37c65185"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__dd37c65185, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__dd37c65185:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__dd37c65185 = True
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
