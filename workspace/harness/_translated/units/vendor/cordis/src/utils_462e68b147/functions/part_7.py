# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea = False
def fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea, unit_5b13a77dc822, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea = True
    try:
        value_5 = local_t2p_l4_683efe3e44_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "prototype", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = False
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
            return value_13
        else:
            pass
        value_14 = local_t2p_l4_683efe3e44_3
        value_15 = state.global_vendor_cordis_src_utils_ts_GeneratorFunc_9f15a4c321
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, "GeneratorFunction", True)
        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_14, value_16, True)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_21 = False
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
            return value_22
        else:
            pass
        value_23 = state.global_vendor_cordis_src_utils_ts_AsyncGenerato_56857a01f8
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, "AsyncGeneratorFunction", True)
        value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Function", True, True)
        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_24, value_25, True)
        value_27 = not (value_26)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        local_t2p_l5_b0cb50bf84_29 = value_29
        value_31 = local_t2p_l5_b0cb50bf84_29
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_34 = local_t2p_l4_683efe3e44_3
            value_35 = state.global_vendor_cordis_src_utils_ts_AsyncGenerato_56857a01f8
            value_35 = value_35._value if not value_35._state else value_35.get()
            value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_35, "AsyncGeneratorFunction", True)
            value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_34, value_36, True)
            value_38 = value_37
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
            value_33 = value_39
        else:
            value_40 = local_t2p_l5_b0cb50bf84_29
            value_33 = value_40
        value_41 = value_33
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
        if value_42:
            value_43 = False
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
            return value_44
        else:
            pass
        value_45 = True
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        return value_46
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d = False
def fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d = True
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l360_0fb3d2e78f_3 = _Cell(value_3)
        value_5 = local_t2p_l360_0fb3d2e78f_3
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1 = False
def fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1, unit_309c3ac679f3, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1 = True
    try:
        def value_1():
            def invoke():
                return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e(state)
            def clone():
                return value_1()
            return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "defineProperty", "@deepseek-ai/cosmokit", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l362_879b73cb89_5 = _Cell(value_5)
        value_7 = local_t2p_l362_879b73cb89_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6(state, local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, local_t2p_l446_a340583acc_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6"
    if not _by_value:
        local_t2p_l444_0c7325cf67_0 = local_t2p_l444_0c7325cf67_0._value if not local_t2p_l444_0c7325cf67_0._state else local_t2p_l444_0c7325cf67_0.get()
        local_t2p_l445_8af2c7bced_1 = local_t2p_l445_8af2c7bced_1._value if not local_t2p_l445_8af2c7bced_1._state else local_t2p_l445_8af2c7bced_1.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6, unit_d0abf5c1cfe2
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_9 as unit_d0abf5c1cfe2
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6 = True
    try:
        value_4 = local_t2p_l444_0c7325cf67_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l445_8af2c7bced_1
        value_7 = unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7 = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7(state, local_t2p_l664_0e5f0726fa_0, local_t2p_l665_f03452befc_1, local_t2p_l666_e16dd55cc3_2, local_t2p_l667_78a377b956_3, local_t2p_l668_105b601752_4, local_t2p_l669_b5eb9cb06d_5, local_t2p_l670_82db0306ec_6, local_t2p_l671_de96e09137_7, local_t2p_l672_cebd02ed0f_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7"
    if not _by_value:
        local_t2p_l664_0e5f0726fa_0 = local_t2p_l664_0e5f0726fa_0._value if not local_t2p_l664_0e5f0726fa_0._state else local_t2p_l664_0e5f0726fa_0.get()
        local_t2p_l665_f03452befc_1 = local_t2p_l665_f03452befc_1._value if not local_t2p_l665_f03452befc_1._state else local_t2p_l665_f03452befc_1.get()
        local_t2p_l666_e16dd55cc3_2 = local_t2p_l666_e16dd55cc3_2._value if not local_t2p_l666_e16dd55cc3_2._state else local_t2p_l666_e16dd55cc3_2.get()
        local_t2p_l670_82db0306ec_6 = local_t2p_l670_82db0306ec_6._value if not local_t2p_l670_82db0306ec_6._state else local_t2p_l670_82db0306ec_6.get()
        local_t2p_l671_de96e09137_7 = local_t2p_l671_de96e09137_7._value if not local_t2p_l671_de96e09137_7._state else local_t2p_l671_de96e09137_7.get()
        local_t2p_l672_cebd02ed0f_8 = local_t2p_l672_cebd02ed0f_8._value if not local_t2p_l672_cebd02ed0f_8._state else local_t2p_l672_cebd02ed0f_8.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7, unit_309c3ac679f3, unit_647b88bc90c4, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7 = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "receiver", False, True)
        local_t2p_l673_c96414d41c_10 = value_10
        value_12 = local_t2p_l673_c96414d41c_10
        value_13 = local_t2p_l664_0e5f0726fa_0
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "noShadow", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_17 = local_t2p_l666_e16dd55cc3_2
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
            value_16 = value_18
        else:
            def value_19():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_19()
                return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
            value_20 = value_19()
            value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:5305", "createShadow", 4.0, "", True, True, value_20, True)
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = local_t2p_l665_f03452befc_1
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
            value_25 = _Cell(value_24)
            value_26 = local_t2p_l670_82db0306ec_6
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l664_0e5f0726fa_0
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "property", True)
            value_30 = _Cell(value_29)
            value_31 = local_t2p_l666_e16dd55cc3_2
            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
            value_33 = _Cell(value_32)
            value_34 = _Vector([value_25, value_27, value_30, value_33], 4)
            local_t2p_l674_d1ce2788bf_34 = _Cell(value_34)
            value_36 = local_t2p_l674_d1ce2788bf_34
            value_37 = value_36
            value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_37, "createShadow", True, True)
            value_16 = value_38
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_16, True)
        def value_40():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_40()
            return _Function(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2, invoke, clone, state._function_code(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2), (state, ))
        value_41 = value_40()
        value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:9005", "applyTraceable", 4.0, "", True, True, value_41, True)
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_44 = local_t2p_l673_c96414d41c_10
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l670_82db0306ec_6
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l671_de96e09137_7
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l672_cebd02ed0f_8
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_46, value_48, value_50, value_52], 4)
        local_t2p_l675_4094721b58_53 = _Cell(value_53)
        value_55 = local_t2p_l675_4094721b58_53
        value_56 = value_55
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_42, value_43, value_56, "applyTraceable", True, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb, unit_647b88bc90c4, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289, invoke, clone, state._function_code(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:4610", "withProps", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79 = False
def fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79(state) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79"
    global _linked_fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79, unit_c3c968ffd7f3
    if not _linked_fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_1 as unit_c3c968ffd7f3
        _linked_fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79 = True
    try:
        value_1 = unit_c3c968ffd7f3.fn_vendor_cordis_src_utils_ts__initializati_f51578e048(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
