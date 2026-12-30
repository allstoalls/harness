# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a = False
def fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
        local_t2p_l65_f9c133897b_1 = local_t2p_l65_f9c133897b_1._value if not local_t2p_l65_f9c133897b_1._state else local_t2p_l65_f9c133897b_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_db75954e930e
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_5 as unit_db75954e930e
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_d142e79e8a = True
    try:
        value_3 = local_t2p_l65_f9c133897b_1
        value_4 = local_t2p_l65_f9c133897b_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l66_5e235f308e_5 = value_5
        value_7 = local_t2p_l66_5e235f308e_5
        value_8 = "_reject"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l67_c324e1f797_10 = value_10
        value_12 = local_t2p_l66_5e235f308e_5
        value_13 = local_t2p_l67_c324e1f797_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l68_7c1e8a52bd_14 = value_14
        value_16 = local_t2p_l68_7c1e8a52bd_14
        value_17 = local_t2p_l66_5e235f308e_5
        value_18 = local_t2p_l67_c324e1f797_10
        value_19 = local_t2p_l65_f9c133897b_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "options_894", True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l65_f9c133897b_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "issues_941", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_21, value_24], 2)
        local_t2p_l69_b7c6e616fa_25 = _Cell(value_25)
        value_27 = local_t2p_l69_b7c6e616fa_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_28, True)
        value_30 = value_29
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_30, True)
        value_32 = local_t2p_l65_f9c133897b_1
        value_33 = local_t2p_l64_adcd6ff785_0
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1):
                return unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285(state, capture0, _Cell(argument1))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285, invoke, clone, state._function_code(unit_db75954e930e.fn_vendor_loader_src_config_group_ts_t2p_as_85ebd73285), (state, capture0,))
        value_38 = value_35(value_34)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327 = False
def fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327(state, local_t2p_l246_0cb76d6b74_0, local_t2p_l247_8ba40fafca_1, local_t2p_l248_babe08786a_2, local_t2p_l249_fdaedc4341_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327"
    if not _by_value:
        local_t2p_l246_0cb76d6b74_0 = local_t2p_l246_0cb76d6b74_0._value if not local_t2p_l246_0cb76d6b74_0._state else local_t2p_l246_0cb76d6b74_0.get()
        local_t2p_l247_8ba40fafca_1 = local_t2p_l247_8ba40fafca_1._value if not local_t2p_l247_8ba40fafca_1._state else local_t2p_l247_8ba40fafca_1.get()
        local_t2p_l248_babe08786a_2 = local_t2p_l248_babe08786a_2._value if not local_t2p_l248_babe08786a_2._state else local_t2p_l248_babe08786a_2.get()
        local_t2p_l249_fdaedc4341_3 = local_t2p_l249_fdaedc4341_3._value if not local_t2p_l249_fdaedc4341_3._state else local_t2p_l249_fdaedc4341_3.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327, unit_259fa5880ff7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_1 as unit_259fa5880ff7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_e4d170b327 = True
    try:
        value_5 = local_t2p_l249_fdaedc4341_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_5, True)
        local_t2p_l250_56655f14ae_6 = value_6
        value_8 = local_t2p_l250_56655f14ae_6
        value_9 = "remove"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l251_ee109d0e5e_11 = value_11
        value_13 = local_t2p_l250_56655f14ae_6
        value_14 = local_t2p_l251_ee109d0e5e_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l252_8ef0626be3_15 = value_15
        value_17 = local_t2p_l252_8ef0626be3_15
        value_18 = local_t2p_l250_56655f14ae_6
        value_19 = local_t2p_l251_ee109d0e5e_11
        value_20 = local_t2p_l249_fdaedc4341_3
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "id_3659", True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l253_976a7ba71d_23 = _Cell(value_23)
        value_25 = local_t2p_l253_976a7ba71d_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = local_t2p_l249_fdaedc4341_3
        value_30 = local_t2p_l246_0cb76d6b74_0
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l247_8ba40fafca_1
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l248_babe08786a_2
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _Cell(value_40)
                value_42 = capture2._value if not capture2._state else capture2.get()
                value_43 = _Cell(value_42)
                return value_36(value_39, value_41, value_43)
            return _Function(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea, invoke, clone, state._function_code(unit_259fa5880ff7.fn_vendor_loader_src_config_group_ts_t2p_as_48803fbcea), (state, capture0, capture1, capture2,))
        value_44 = value_36(value_31, value_33, value_35)
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_44, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d = False
def fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d"
    if not _by_value:
        local_t2p_l359_4d42653e51_0 = local_t2p_l359_4d42653e51_0._value if not local_t2p_l359_4d42653e51_0._state else local_t2p_l359_4d42653e51_0.get()
        local_t2p_l360_0fb3d2e78f_1 = local_t2p_l360_0fb3d2e78f_1._value if not local_t2p_l360_0fb3d2e78f_1._state else local_t2p_l360_0fb3d2e78f_1.get()
    global _linked_fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d, unit_8996efbea591, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d:
        from harness._translated.units.vendor.loader.src.config.group_07bf516404.functions import part_0 as unit_8996efbea591
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_group_ts_t2p_as_ed7543cf2d = True
    try:
        value_3 = local_t2p_l360_0fb3d2e78f_1
        value_4 = local_t2p_l360_0fb3d2e78f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "oldConfig_3220", value_5, True)
        value_7 = local_t2p_l360_0fb3d2e78f_1
        value_8 = local_t2p_l359_4d42653e51_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0, invoke, clone, state._function_code(unit_8996efbea591.fn_vendor_loader_src_config_group_ts_t2p_as_8c04ee3bd0), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value
