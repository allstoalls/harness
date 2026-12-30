# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__30df951f31 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__30df951f31(state) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__30df951f31"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__30df951f31, unit_5f1acd6a945c, unit_b692c8740207, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__30df951f31:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__30df951f31 = True
    try:
        value_1 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60"
    if not _by_value:
        local_t2p_l131_8161343142_0 = local_t2p_l131_8161343142_0._value if not local_t2p_l131_8161343142_0._state else local_t2p_l131_8161343142_0.get()
        local_t2p_l132_5f21fb8a24_1 = local_t2p_l132_5f21fb8a24_1._value if not local_t2p_l132_5f21fb8a24_1._state else local_t2p_l132_5f21fb8a24_1.get()
        local_t2p_l133_93c8fd8dd5_2 = local_t2p_l133_93c8fd8dd5_2._value if not local_t2p_l133_93c8fd8dd5_2._state else local_t2p_l133_93c8fd8dd5_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60, unit_51fda80c043a, unit_621a3ceec29a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_47_0ccd615b60 = True
    try:
        value_4 = local_t2p_l131_8161343142_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l132_5f21fb8a24_1
        value_7 = local_t2p_l133_93c8fd8dd5_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l133_93c8fd8dd5_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = local_t2p_l133_93c8fd8dd5_2
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 2.0, True)
        value_14 = unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_method__9bec1aec8d(state, value_5, value_6, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9499_696cd539f5 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_9499_696cd539f5(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, local_t2p_l171_a234491217_4, local_t2p_l172_329f1406cf_5, local_t2p_l173_06567c6827_6, local_t2p_l174_40543aba3e_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_9499_696cd539f5"
    if not _by_value:
        local_t2p_l168_b0cb593167_1 = local_t2p_l168_b0cb593167_1._value if not local_t2p_l168_b0cb593167_1._state else local_t2p_l168_b0cb593167_1.get()
        local_t2p_l169_cfb1510321_2 = local_t2p_l169_cfb1510321_2._value if not local_t2p_l169_cfb1510321_2._state else local_t2p_l169_cfb1510321_2.get()
        local_t2p_l170_ee05324780_3 = local_t2p_l170_ee05324780_3._value if not local_t2p_l170_ee05324780_3._state else local_t2p_l170_ee05324780_3.get()
        local_t2p_l171_a234491217_4 = local_t2p_l171_a234491217_4._value if not local_t2p_l171_a234491217_4._state else local_t2p_l171_a234491217_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9499_696cd539f5, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_bfeebae9a157, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9499_696cd539f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9499_696cd539f5 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l175_9a4619eb6b_9 = value_9
        value_11 = local_t2p_l175_9a4619eb6b_9
        def value_12():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_12()
            return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd), (state, ))
        value_13 = value_12()
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:7473", "locate", 2.0, "", True, True, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = local_t2p_l171_a234491217_4
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l169_cfb1510321_2
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_18, value_21], 2)
        local_t2p_l176_e12fe5541c_22 = _Cell(value_22)
        value_24 = local_t2p_l176_e12fe5541c_22
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_25, "locate", True, True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_26, True)
        value_28 = local_t2p_l175_9a4619eb6b_9
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        value_31 = not (value_30)
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_35 = local_t2p_l170_ee05324780_3
            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
            raise _Thrown("_exception_e18b50ad06c684", value_36, True)
        else:
            pass
        value_37 = local_t2p_l175_9a4619eb6b_9
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "impl", True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
        if value_40:
            value_41 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_41 = value_41._value if not value_41._state else value_41.get()
            value_42 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_41, "getTraceable", "getTraceable", True)
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_44 = local_t2p_l168_b0cb593167_1
            value_45 = _Cell(value_44)
            value_46 = local_t2p_l175_9a4619eb6b_9
            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "impl", True)
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "value", True)
            value_50 = _Cell(value_49)
            value_51 = _Vector([value_45, value_50], 2)
            local_t2p_l177_6943ff4e80_51 = _Cell(value_51)
            value_53 = local_t2p_l177_6943ff4e80_51
            value_54 = value_53
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_42, value_43, value_54, "getTraceable", True, True)
            raise _Return(value_55)
        else:
            pass
        value_56 = local_t2p_l170_ee05324780_3
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
        local_t2p_l178_3fae759af4_57 = value_57
        value_59 = "message"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        local_t2p_l179_3f91bb9e57_60 = value_60
        value_62 = "cannot get required service \""
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = local_t2p_l169_cfb1510321_2
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_65, True)
        value_67 = "\" in inactive context"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_66, value_68, True)
        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_63, value_69, True)
        local_t2p_l180_1b5db7117d_70 = value_70
        value_72 = local_t2p_l178_3fae759af4_57
        value_73 = local_t2p_l179_3f91bb9e57_60
        value_74 = local_t2p_l180_1b5db7117d_70
        value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_72, value_73, value_74, True, True)
        value_76 = local_t2p_l180_1b5db7117d_70
        value_77 = value_76
        value_78 = value_77
        value_79 = local_t2p_l170_ee05324780_3
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
        raise _Thrown("_exception_e18b50ad06c684", value_80, True)
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_81)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d3f100a137 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__d3f100a137(state, local_t2p_l322_de35ee4485_0, local_t2p_l323_ed570822ba_1, local_t2p_l324_b4cf9a5979_2, local_t2p_l325_70cef00322_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__d3f100a137"
    if not _by_value:
        local_t2p_l323_ed570822ba_1 = local_t2p_l323_ed570822ba_1._value if not local_t2p_l323_ed570822ba_1._state else local_t2p_l323_ed570822ba_1.get()
        local_t2p_l324_b4cf9a5979_2 = local_t2p_l324_b4cf9a5979_2._value if not local_t2p_l324_b4cf9a5979_2._state else local_t2p_l324_b4cf9a5979_2.get()
        local_t2p_l325_70cef00322_3 = local_t2p_l325_70cef00322_3._value if not local_t2p_l325_70cef00322_3._state else local_t2p_l325_70cef00322_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d3f100a137, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d3f100a137:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d3f100a137 = True
    try:
        value_5 = local_t2p_l325_70cef00322_3
        local_t2p_l326_c078a6d1d4_5 = value_5
        value_7 = local_t2p_l326_c078a6d1d4_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = True
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
            value_10 = value_12
        else:
            value_13 = local_t2p_l326_c078a6d1d4_5
            value_10 = value_13
        value_14 = value_10
        local_t2p_l327_e6eb69a503_14 = value_14
        value_16 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_16, "getTraceable", "getTraceable", True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = local_t2p_l323_ed570822ba_1
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "ctx", True)
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l323_ed570822ba_1
        local_t2p_l328_670452ffce_22 = value_22
        value_24 = local_t2p_l328_670452ffce_22
        value_25 = "_getImpl"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_24, value_26, True)
        local_t2p_l329_66e44cccec_27 = value_27
        value_29 = local_t2p_l328_670452ffce_22
        value_30 = local_t2p_l329_66e44cccec_27
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_29, value_30, True)
        local_t2p_l330_a7a556d2e6_31 = value_31
        value_33 = local_t2p_l330_a7a556d2e6_31
        value_34 = local_t2p_l328_670452ffce_22
        value_35 = local_t2p_l329_66e44cccec_27
        value_36 = local_t2p_l324_b4cf9a5979_2
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l327_e6eb69a503_14
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_37, value_39], 2)
        local_t2p_l331_04a0b96ad3_40 = _Cell(value_40)
        value_42 = local_t2p_l331_04a0b96ad3_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_34, value_35, value_43, True)
        value_45 = value_44
        local_t2p_l332_2e8e5cea2c_45 = value_45
        value_47 = local_t2p_l332_2e8e5cea2c_45
        value_48 = value_47.tag
        value_49 = value_48 == 0
        value_50 = value_49
        if not value_49:
            value_51 = local_t2p_l332_2e8e5cea2c_45
            value_52 = value_51.tag
            value_53 = value_52 == 1
            value_50 = value_53
        if value_50:
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_54 = value_55
        else:
            value_56 = local_t2p_l332_2e8e5cea2c_45
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "value", True)
            value_54 = value_57
        value_58 = value_54
        value_59 = _Cell(value_58)
        value_60 = _Vector([value_21, value_59], 2)
        local_t2p_l333_c4a0bbdee7_60 = _Cell(value_60)
        value_62 = local_t2p_l333_c4a0bbdee7_60
        value_63 = value_62
        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_63, "getTraceable", True, True)
        return value_64
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_65
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1692_3789df4694 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1692_3789df4694(state, local_t2p_l625_0c37b66775_0, local_t2p_l626_61cc1c48af_1, local_t2p_l627_ec02110cf1_2, local_t2p_l628_7e537a3793_3, local_t2p_l629_84820646ce_4, local_t2p_l630_3cf3c6f06c_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1692_3789df4694"
    if not _by_value:
        local_t2p_l626_61cc1c48af_1 = local_t2p_l626_61cc1c48af_1._value if not local_t2p_l626_61cc1c48af_1._state else local_t2p_l626_61cc1c48af_1.get()
        local_t2p_l627_ec02110cf1_2 = local_t2p_l627_ec02110cf1_2._value if not local_t2p_l627_ec02110cf1_2._state else local_t2p_l627_ec02110cf1_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1692_3789df4694, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1692_3789df4694:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1692_3789df4694 = True
    try:
        value_7 = local_t2p_l626_61cc1c48af_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "props", True)
        value_9 = local_t2p_l627_ec02110cf1_2
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_8, value_10, True, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1795_5dbb413dc9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1795_5dbb413dc9(state, local_t2p_l881_b4a7eb71be_0, local_t2p_l882_9d551eadc5_1, local_t2p_l883_04753322ef_2, local_t2p_l884_c044311f5f_3, local_t2p_l885_4a798794b6_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1795_5dbb413dc9"
    if not _by_value:
        local_t2p_l885_4a798794b6_4 = local_t2p_l885_4a798794b6_4._value if not local_t2p_l885_4a798794b6_4._state else local_t2p_l885_4a798794b6_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1795_5dbb413dc9, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1795_5dbb413dc9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1795_5dbb413dc9 = True
    try:
        value_6 = local_t2p_l885_4a798794b6_4
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l885_4a798794b6_4
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_7, value_9], 2)
        local_t2p_l886_1e2d09f06c_10 = _Cell(value_10)
        value_12 = local_t2p_l886_1e2d09f06c_10
        value_13 = value_12
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9b6d29ed7b = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__9b6d29ed7b(state, local_t2p_l1024_b77f686448_0, local_t2p_l1025_d9659c70bd_1, local_t2p_l1026_e9986fd524_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__9b6d29ed7b"
    if not _by_value:
        local_t2p_l1024_b77f686448_0 = local_t2p_l1024_b77f686448_0._value if not local_t2p_l1024_b77f686448_0._state else local_t2p_l1024_b77f686448_0.get()
        local_t2p_l1025_d9659c70bd_1 = local_t2p_l1025_d9659c70bd_1._value if not local_t2p_l1025_d9659c70bd_1._state else local_t2p_l1025_d9659c70bd_1.get()
        local_t2p_l1026_e9986fd524_2 = local_t2p_l1026_e9986fd524_2._value if not local_t2p_l1026_e9986fd524_2._state else local_t2p_l1026_e9986fd524_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9b6d29ed7b, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_af5f5a333bcf, unit_d79bc5f7d0bd, unit_eadacdd80e84
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9b6d29ed7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__9b6d29ed7b = True
    try:
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Proxy", True, True)
        value_5 = local_t2p_l1026_e9986fd524_2
        value_6 = _Cell(value_5)
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1027_13f322c0dc_7 = value_7
        value_9 = local_t2p_l1027_13f322c0dc_7
        value_10 = local_t2p_l1024_b77f686448_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1025_d9659c70bd_1
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_call_19_8169306970(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                return value_14(value_16, value_19)
            return _Function(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_call_19_8169306970, invoke, clone, state._function_code(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_call_19_8169306970), (state, capture0, capture1,))
        value_20 = value_14(value_11, value_13)
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "apply", 3.0, "", False, True, value_20, True)
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "apply", value_21, True)
        value_23 = local_t2p_l1027_13f322c0dc_7
        value_24 = local_t2p_l1024_b77f686448_0
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1025_d9659c70bd_1
        value_27 = _Cell(value_26)
        def value_28(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                value_31 = capture1._value if not capture1._state else capture1.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                return value_28(value_30, value_33)
            return _Function(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb, invoke, clone, state._function_code(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb), (state, capture0, capture1,))
        value_34 = value_28(value_25, value_27)
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "construct", 3.0, "", False, True, value_34, True)
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_23, "construct", value_35, True)
        value_37 = local_t2p_l1027_13f322c0dc_7
        value_38 = value_37
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_6, value_39], 2)
        local_t2p_l1028_479a90378c_40 = _Cell(value_40)
        value_42 = local_t2p_l1028_479a90378c_40
        value_43 = value_42
        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_4, value_43, True)
        return value_44
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_45
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__7088ec2fc3 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__7088ec2fc3(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__7088ec2fc3"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__7088ec2fc3, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__7088ec2fc3:
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__7088ec2fc3 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
