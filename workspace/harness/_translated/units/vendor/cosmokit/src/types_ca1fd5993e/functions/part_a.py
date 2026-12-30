# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_27_27cf75a4d0 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_27_27cf75a4d0(state, local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1, local_t2p_l328_670452ffce_2, local_t2p_l329_66e44cccec_3, local_t2p_l330_a7a556d2e6_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_27_27cf75a4d0"
    if not _by_value:
        local_t2p_l326_c078a6d1d4_0 = local_t2p_l326_c078a6d1d4_0._value if not local_t2p_l326_c078a6d1d4_0._state else local_t2p_l326_c078a6d1d4_0.get()
        local_t2p_l327_e6eb69a503_1 = local_t2p_l327_e6eb69a503_1._value if not local_t2p_l327_e6eb69a503_1._state else local_t2p_l327_e6eb69a503_1.get()
        local_t2p_l328_670452ffce_2 = local_t2p_l328_670452ffce_2._value if not local_t2p_l328_670452ffce_2._state else local_t2p_l328_670452ffce_2.get()
        local_t2p_l329_66e44cccec_3 = local_t2p_l329_66e44cccec_3._value if not local_t2p_l329_66e44cccec_3._state else local_t2p_l329_66e44cccec_3.get()
        local_t2p_l330_a7a556d2e6_4 = local_t2p_l330_a7a556d2e6_4._value if not local_t2p_l330_a7a556d2e6_4._state else local_t2p_l330_a7a556d2e6_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_27_27cf75a4d0, unit_51fda80c043a, unit_63eca28218a2
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_27_27cf75a4d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_4 as unit_63eca28218a2
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_27_27cf75a4d0 = True
    try:
        value_6 = local_t2p_l326_c078a6d1d4_0
        value_7 = local_t2p_l330_a7a556d2e6_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l327_e6eb69a503_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l328_670452ffce_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l329_66e44cccec_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l330_a7a556d2e6_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_4284_3e4e335443 = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_4284_3e4e335443(state, local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, local_t2p_l337_e2a8cb9c5b_2, local_t2p_l338_73e917c1d2_3, local_t2p_l339_697156627f_4, local_t2p_l340_8671252379_5, local_t2p_l341_e05c5baa67_6, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_4284_3e4e335443"
    if not _by_value:
        local_t2p_l335_a902c26e78_0 = local_t2p_l335_a902c26e78_0._value if not local_t2p_l335_a902c26e78_0._state else local_t2p_l335_a902c26e78_0.get()
        local_t2p_l336_38fbb941ca_1 = local_t2p_l336_38fbb941ca_1._value if not local_t2p_l336_38fbb941ca_1._state else local_t2p_l336_38fbb941ca_1.get()
        local_t2p_l340_8671252379_5 = local_t2p_l340_8671252379_5._value if not local_t2p_l340_8671252379_5._state else local_t2p_l340_8671252379_5.get()
        local_t2p_l341_e05c5baa67_6 = local_t2p_l341_e05c5baa67_6._value if not local_t2p_l341_e05c5baa67_6._state else local_t2p_l341_e05c5baa67_6.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_4284_3e4e335443, unit_0d6800c00f43, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_4284_3e4e335443:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_4284_3e4e335443 = True
    try:
        value_8 = local_t2p_l336_38fbb941ca_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        local_t2p_l342_b343c6b969_9 = value_9
        value_11 = local_t2p_l341_e05c5baa67_6
        local_t2p_l343_a5205c3b57_11 = value_11
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l344_14dfc5db96_13 = value_13
        value_15 = local_t2p_l344_14dfc5db96_13
        value_16 = "apply"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l345_3f7dd99a61_18 = value_18
        value_20 = local_t2p_l344_14dfc5db96_13
        value_21 = local_t2p_l345_3f7dd99a61_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l346_6915abd1f2_22 = value_22
        value_24 = local_t2p_l346_6915abd1f2_22
        value_25 = local_t2p_l344_14dfc5db96_13
        value_26 = local_t2p_l345_3f7dd99a61_18
        def value_27():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_27()
            return _Function(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6, invoke, clone, state._function_code(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6), (state, ))
        value_28 = value_27()
        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:3574", "clone", 1.0, "", True, True, value_28, True)
        value_30 = _Cell(value_29)
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l340_8671252379_5
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l335_a902c26e78_0
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_34, value_36], 2)
        local_t2p_l347_8684e3be51_37 = _Cell(value_37)
        value_39 = local_t2p_l347_8684e3be51_37
        value_40 = value_39
        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_40, True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_30, value_32, value_42], 3)
        local_t2p_l348_5ae7dcd2e8_43 = _Cell(value_43)
        value_45 = local_t2p_l348_5ae7dcd2e8_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_46, True)
        value_48 = value_47
        local_t2p_l349_5e2d6d5316_48 = value_48
        value_50 = local_t2p_l342_b343c6b969_9
        value_51 = local_t2p_l343_a5205c3b57_11
        value_52 = local_t2p_l349_5e2d6d5316_48
        value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_50, value_51, value_52, True, True)
        value_54 = local_t2p_l349_5e2d6d5316_48
        value_55 = value_54
        value_56 = value_55
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_57
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6348_ebdd4c6ce6 = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_6348_ebdd4c6ce6(state, local_t2p_l415_301f0c8f2d_0, local_t2p_l416_80449e707c_1, local_t2p_l417_d86c330bbb_2, local_t2p_l418_86f5d81ddc_3, local_t2p_l419_2e543eb58d_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_6348_ebdd4c6ce6"
    if not _by_value:
        local_t2p_l418_86f5d81ddc_3 = local_t2p_l418_86f5d81ddc_3._value if not local_t2p_l418_86f5d81ddc_3._state else local_t2p_l418_86f5d81ddc_3.get()
        local_t2p_l419_2e543eb58d_4 = local_t2p_l419_2e543eb58d_4._value if not local_t2p_l419_2e543eb58d_4._state else local_t2p_l419_2e543eb58d_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6348_ebdd4c6ce6, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6348_ebdd4c6ce6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6348_ebdd4c6ce6 = True
    try:
        value_6 = local_t2p_l418_86f5d81ddc_3
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "source", True)
        value_8 = local_t2p_l419_2e543eb58d_4
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "source", True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        local_t2p_l420_2323411c5e_12 = value_12
        value_14 = local_t2p_l420_2323411c5e_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_17 = local_t2p_l418_86f5d81ddc_3
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "flags", True)
            value_19 = local_t2p_l419_2e543eb58d_4
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "flags", True)
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_20, True)
            value_22 = value_21
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
            value_16 = value_23
        else:
            value_24 = local_t2p_l420_2323411c5e_12
            value_16 = value_24
        value_25 = value_16
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6928_e1f2be3be0 = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_6928_e1f2be3be0(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3, local_t2p_l462_8dbc4a143e_4, local_t2p_l463_04970c883d_5, local_t2p_l464_06b95a23fa_6, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_6928_e1f2be3be0"
    if not _by_value:
        local_t2p_l458_738c2d6f83_0 = local_t2p_l458_738c2d6f83_0._value if not local_t2p_l458_738c2d6f83_0._state else local_t2p_l458_738c2d6f83_0.get()
        local_t2p_l459_f025a8fe43_1 = local_t2p_l459_f025a8fe43_1._value if not local_t2p_l459_f025a8fe43_1._state else local_t2p_l459_f025a8fe43_1.get()
        local_t2p_l460_9b507ad7c4_2 = local_t2p_l460_9b507ad7c4_2._value if not local_t2p_l460_9b507ad7c4_2._state else local_t2p_l460_9b507ad7c4_2.get()
        local_t2p_l464_06b95a23fa_6 = local_t2p_l464_06b95a23fa_6._value if not local_t2p_l464_06b95a23fa_6._state else local_t2p_l464_06b95a23fa_6.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6928_e1f2be3be0, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6928_e1f2be3be0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6928_e1f2be3be0 = True
    try:
        value_8 = local_t2p_l458_738c2d6f83_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l459_f025a8fe43_1
        value_12 = local_t2p_l464_06b95a23fa_6
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l460_9b507ad7c4_2
        value_16 = local_t2p_l464_06b95a23fa_6
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_15, value_16, True)
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_14, value_18], 2)
        local_t2p_l465_674f3ec0aa_19 = _Cell(value_19)
        value_21 = local_t2p_l465_674f3ec0aa_19
        value_22 = value_21
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_22, "compare", True, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value
