# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe = False
def fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe(state) -> None:
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe = True
    try:
        value_1 = state.global_vendor_cordis_src_service_ts_Service_498_0ed31409b8
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Service", False, True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = local_t2p_l1_135d58562b_2
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1, argument2, argument3):
                return fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = local_t2p_l2_2f5406a576_4
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "Service", value_11, value_12, True)
        local_t2p_l3_4724bf89c3_13 = value_13
        value_15 = local_t2p_l3_4724bf89c3_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "prototype", True)
        local_t2p_l4_683efe3e44_16 = value_16
        value_18 = local_t2p_l4_683efe3e44_16
        value_19 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_19, "symbols", "symbols", True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "filter", True)
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_21, True)
        value_23 = local_t2p_l1_135d58562b_2
        value_24 = _Cell(value_23)
        def value_25(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _Cell(value_26)
                return value_25(value_27)
            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911), (state, capture0,))
        value_28 = value_25(value_24)
        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 1.0, value_28, True)
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_18, value_22, value_29, "method", True)
        value_31 = local_t2p_l4_683efe3e44_16
        value_32 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_32, "symbols", "symbols", True)
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "extend", True)
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_34, True)
        value_36 = local_t2p_l1_135d58562b_2
        value_37 = _Cell(value_36)
        def value_38(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _Cell(value_39)
                return value_38(value_40)
            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025), (state, capture0,))
        value_41 = value_38(value_37)
        value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 1.0, value_41, True)
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_31, value_35, value_42, "method", True)
        value_44 = local_t2p_l4_683efe3e44_16
        value_45 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_45, "symbols", "symbols", True)
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "mergeIntercept", True)
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_47, True)
        value_49 = local_t2p_l1_135d58562b_2
        value_50 = _Cell(value_49)
        def value_51(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _Cell(value_52)
                return value_51(value_53)
            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1), (state, capture0,))
        value_54 = value_51(value_50)
        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 0.0, value_54, True)
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_44, value_48, value_55, "method", True)
        value_57 = local_t2p_l4_683efe3e44_16
        value_58 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_58 = value_58._value if not value_58._state else value_58.get()
        value_59 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_58, "symbols", "symbols", True)
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "resolveIntercept", True)
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_60, True)
        value_62 = local_t2p_l1_135d58562b_2
        value_63 = _Cell(value_62)
        def value_64(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _Cell(value_65)
                return value_64(value_66)
            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739), (state, capture0,))
        value_67 = value_64(value_63)
        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 0.0, value_67, True)
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_57, value_61, value_68, "method", True)
        value_70 = local_t2p_l3_4724bf89c3_13
        value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "hasInstance", True)
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_72, True)
        value_74 = local_t2p_l1_135d58562b_2
        value_75 = _Cell(value_74)
        def value_76(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_77 = capture0._value if not capture0._state else capture0.get()
                value_78 = _Cell(value_77)
                return value_76(value_78)
            return _Function(fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593), (state, capture0,))
        value_79 = value_76(value_75)
        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 1.0, value_79, True)
        value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_70, value_73, value_80, "method", True)
        value_82 = local_t2p_l1_135d58562b_2
        value_83 = local_t2p_l3_4724bf89c3_13
        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_83, True)
        value_85 = local_t2p_l3_4724bf89c3_13
        local_t2p_l5_b0cb50bf84_85 = value_85
        value_87 = local_t2p_l3_4724bf89c3_13
        value_88 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_88 = value_88._value if not value_88._state else value_88.get()
        value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_88, "symbols", "symbols", True)
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "init", True)
        value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_87, "init", value_90, True)
        value_92 = local_t2p_l3_4724bf89c3_13
        local_t2p_l6_67104717c4_92 = value_92
        value_94 = local_t2p_l3_4724bf89c3_13
        value_95 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_95 = value_95._value if not value_95._state else value_95.get()
        value_96 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_95, "symbols", "symbols", True)
        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "check", True)
        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_94, "check", value_97, True)
        value_99 = local_t2p_l3_4724bf89c3_13
        local_t2p_l7_cf2c831fd4_99 = value_99
        value_101 = local_t2p_l3_4724bf89c3_13
        value_102 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_102 = value_102._value if not value_102._state else value_102.get()
        value_103 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_102, "symbols", "symbols", True)
        value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, "invoke", True)
        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_101, "invoke", value_104, True)
        value_106 = local_t2p_l3_4724bf89c3_13
        local_t2p_l8_73d7c64049_106 = value_106
        value_108 = local_t2p_l3_4724bf89c3_13
        value_109 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_109 = value_109._value if not value_109._state else value_109.get()
        value_110 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_109, "symbols", "symbols", True)
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "metadata", True)
        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_108, "metadata", value_111, True)
        value_113 = local_t2p_l3_4724bf89c3_13
        local_t2p_l9_48b1474cb7_113 = value_113
        value_115 = local_t2p_l3_4724bf89c3_13
        value_116 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_116 = value_116._value if not value_116._state else value_116.get()
        value_117 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_116, "symbols", "symbols", True)
        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, "extend", True)
        value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_115, "extend", value_118, True)
        value_120 = local_t2p_l3_4724bf89c3_13
        local_t2p_l10_bfb1783f2d_120 = value_120
        value_122 = local_t2p_l3_4724bf89c3_13
        value_123 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_123 = value_123._value if not value_123._state else value_123.get()
        value_124 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_123, "symbols", "symbols", True)
        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_124, "tracker", True)
        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_122, "tracker", value_125, True)
        value_127 = local_t2p_l3_4724bf89c3_13
        local_t2p_l11_3de17e38ad_127 = value_127
        value_129 = local_t2p_l3_4724bf89c3_13
        value_130 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_130 = value_130._value if not value_130._state else value_130.get()
        value_131 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_130, "symbols", "symbols", True)
        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_131, "mergeIntercept", True)
        value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_129, "mergeIntercept", value_132, True)
        value_134 = local_t2p_l3_4724bf89c3_13
        local_t2p_l12_ce5cecb714_134 = value_134
        value_136 = local_t2p_l3_4724bf89c3_13
        value_137 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_137 = value_137._value if not value_137._state else value_137.get()
        value_138 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_137, "symbols", "symbols", True)
        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "resolveIntercept", True)
        value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_136, "resolveIntercept", value_139, True)
        value_141 = local_t2p_l3_4724bf89c3_13
        value_142 = value_141
        value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_142, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841 = False
def fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_b692c8740207, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
        local_t2p_l13_7c5e0b83ce_9 = _Cell(value_9)
        value_11 = local_t2p_l13_7c5e0b83ce_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc = False
def fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc(state) -> None:
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__46c72893cc = True
    try:
        value_1 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf = False
def fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf = True
    try:
        value_1 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Service", value_1, "Service_498", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l14_1e0578a88a_6 = _Cell(value_6)
        value_8 = local_t2p_l14_1e0578a88a_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_module__b732360b06 = False
def fn_vendor_cordis_src_service_ts_t2p_module__b732360b06(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__b732360b06"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__b732360b06, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__b732360b06:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__b732360b06 = True
    try:
        def value_1():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5(state)
            def clone():
                return value_1()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "defineProperty", "@deepseek-ai/cosmokit", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5(state)
            def clone():
                return value_5()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "isNullable", "@deepseek-ai/cosmokit", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3(state)
            def clone():
                return value_9()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "Context", "./context.ts", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5(state)
            def clone():
                return value_13()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "locate", "./reflect.ts", value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "createCallable", "./utils.ts", value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state)
            def clone():
                return value_21()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "joinPrototype", "./utils.ts", value_22, True)
        value_24 = _Cell(value_23)
        def value_25():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state)
            def clone():
                return value_25()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b), (state, ))
        value_26 = value_25()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "normalizeServiceName", "./utils.ts", value_26, True)
        value_28 = _Cell(value_27)
        def value_29():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state)
            def clone():
                return value_29()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b), (state, ))
        value_30 = value_29()
        value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "symbols", "./utils.ts", value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24, value_28, value_32], 8)
        local_t2p_l15_c11a0aeb31_33 = _Cell(value_33)
        value_35 = local_t2p_l15_c11a0aeb31_33
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5 = False
def fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__1fd370cae5 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3 = False
def fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3, unit_b9f644c79035
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3:
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__400bd4bac3 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5 = False
def fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5, unit_b692c8740207
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5:
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__fab79510b5 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b = False
def fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__1133cf5a5b = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad = False
def fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad"
    if not _by_value:
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad = True
    try:
        value_4 = local_t2p_l18_8601e4b9fd_2
        value_5 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, "symbols", "symbols", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "isolate", True)
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_4, value_7, True)
        value_9 = local_t2p_l17_abcbcd630c_1
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "name", True)
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_10, True)
        value_12 = local_t2p_l17_abcbcd630c_1
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "ctx", True)
        value_14 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_14, "symbols", "symbols", True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "isolate", True)
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_13, value_16, True)
        value_18 = local_t2p_l17_abcbcd630c_1
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "name", True)
        value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_17, value_19, True)
        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_20, True)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        return value_23
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911 = False
def fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_0 = local_t2p_l19_4c1a73dcb3_0._value if not local_t2p_l19_4c1a73dcb3_0._state else local_t2p_l19_4c1a73dcb3_0.get()
        local_t2p_l20_414de710bd_1 = local_t2p_l20_414de710bd_1._value if not local_t2p_l20_414de710bd_1._state else local_t2p_l20_414de710bd_1.get()
        local_t2p_l21_5df930dc86_2 = local_t2p_l21_5df930dc86_2._value if not local_t2p_l21_5df930dc86_2._state else local_t2p_l21_5df930dc86_2.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_service_ts_t2p_call_27_80a0c8d911 = True
    try:
        value_4 = local_t2p_l19_4c1a73dcb3_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l20_414de710bd_1
        value_7 = local_t2p_l21_5df930dc86_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn_vendor_cordis_src_service_ts_t2p_method__c350c5a1ad(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0 = False
def fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
        local_t2p_l24_80c640f929_2 = local_t2p_l24_80c640f929_2._value if not local_t2p_l24_80c640f929_2._state else local_t2p_l24_80c640f929_2.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", True, True)
        local_t2p_l25_e68f9c066f_4 = value_4
        value_6 = local_t2p_l25_e68f9c066f_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_7, True)
        value_9 = local_t2p_l23_70c7383ef8_1
        value_10 = local_t2p_l22_ac72df1520_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "Service", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "invoke", True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_12, True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_15 = value_15._value if not value_15._state else value_15.get()
            value_16 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_15, "createCallable", "createCallable", True)
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_18 = local_t2p_l23_70c7383ef8_1
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "name", True)
            value_20 = _Cell(value_19)
            value_21 = local_t2p_l23_70c7383ef8_1
            value_22 = _Cell(value_21)
            value_23 = local_t2p_l23_70c7383ef8_1
            value_24 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_24 = value_24._value if not value_24._state else value_24.get()
            value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_24, "symbols", "symbols", True)
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "tracker", True)
            value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_23, value_26, True)
            value_28 = _Cell(value_27)
            value_29 = _Vector([value_20, value_22, value_28], 3)
            local_t2p_l26_3953cfda15_29 = _Cell(value_29)
            value_31 = local_t2p_l26_3953cfda15_29
            value_32 = value_31
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_16, value_17, value_32, "createCallable", True, True)
            local_t2p_l27_bbe1d21ecf_33 = value_33
            value_35 = local_t2p_l25_e68f9c066f_4
            value_36 = local_t2p_l27_bbe1d21ecf_33
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_35, value_36, True)
            value_38 = local_t2p_l27_bbe1d21ecf_33
            value_39 = value_38
            value_40 = value_39
        else:
            value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l28_fa5f01525c_41 = value_41
            value_43 = local_t2p_l28_fa5f01525c_41
            value_44 = "create"
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
            local_t2p_l29_4c5d1997b2_46 = value_46
            value_48 = local_t2p_l28_fa5f01525c_41
            value_49 = local_t2p_l29_4c5d1997b2_46
            value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
            local_t2p_l30_f4b3324412_50 = value_50
            value_52 = local_t2p_l30_f4b3324412_50
            value_53 = local_t2p_l28_fa5f01525c_41
            value_54 = local_t2p_l29_4c5d1997b2_46
            value_55 = local_t2p_l23_70c7383ef8_1
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_56], 1)
            local_t2p_l31_c45a39a612_57 = _Cell(value_57)
            value_59 = local_t2p_l31_c45a39a612_57
            value_60 = value_59
            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_60, True)
            value_62 = value_61
            local_t2p_l32_adacdc6612_62 = value_62
            value_64 = local_t2p_l25_e68f9c066f_4
            value_65 = local_t2p_l32_adacdc6612_62
            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_64, value_65, True)
            value_67 = local_t2p_l32_adacdc6612_62
            value_68 = value_67
            value_69 = value_68
        value_70 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l33_2273933e52_70 = value_70
        value_72 = local_t2p_l33_2273933e52_70
        value_73 = "assign"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_72, value_74, True)
        local_t2p_l34_ff37ecc8ca_75 = value_75
        value_77 = local_t2p_l33_2273933e52_70
        value_78 = local_t2p_l34_ff37ecc8ca_75
        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_77, value_78, True)
        local_t2p_l35_b2aa569bbd_79 = value_79
        value_81 = local_t2p_l35_b2aa569bbd_79
        value_82 = local_t2p_l33_2273933e52_70
        value_83 = local_t2p_l34_ff37ecc8ca_75
        value_84 = local_t2p_l25_e68f9c066f_4
        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84, True)
        value_86 = _Cell(value_85)
        value_87 = local_t2p_l24_80c640f929_2
        value_88 = _Cell(value_87)
        value_89 = _Vector([value_86, value_88], 2)
        local_t2p_l36_817f2a98e4_89 = _Cell(value_89)
        value_91 = local_t2p_l36_817f2a98e4_89
        value_92 = value_91
        value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_81, value_82, value_83, value_92, True)
        value_94 = value_93
        return value_94
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_95
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025 = False
def fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l38_1ba6fabe56_1 = local_t2p_l38_1ba6fabe56_1._value if not local_t2p_l38_1ba6fabe56_1._state else local_t2p_l38_1ba6fabe56_1.get()
        local_t2p_l39_f5e4bdac94_2 = local_t2p_l39_f5e4bdac94_2._value if not local_t2p_l39_f5e4bdac94_2._state else local_t2p_l39_f5e4bdac94_2.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_service_ts_t2p_call_29_b5fc075025 = True
    try:
        value_4 = local_t2p_l37_91a9f6584d_0
        value_5 = local_t2p_l38_1ba6fabe56_1
        value_6 = local_t2p_l39_f5e4bdac94_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = fn_vendor_cordis_src_service_ts_t2p_method__3d947c93a0(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139 = False
def fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_2 = local_t2p_l42_cf6373f4d7_2._value if not local_t2p_l42_cf6373f4d7_2._state else local_t2p_l42_cf6373f4d7_2.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139 = True
    try:
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l43_afdf41e8b9_4 = value_4
        value_6 = local_t2p_l43_afdf41e8b9_4
        value_7 = "assign"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l44_98e87f3811_9 = value_9
        value_11 = local_t2p_l43_afdf41e8b9_4
        value_12 = local_t2p_l44_98e87f3811_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l45_43479e4ff3_13 = value_13
        value_15 = local_t2p_l45_43479e4ff3_13
        value_16 = local_t2p_l43_afdf41e8b9_4
        value_17 = local_t2p_l44_98e87f3811_9
        value_18 = _Vector([], 0)
        local_t2p_l46_1d7e83e9bb_18 = _Cell(value_18)
        value_20 = local_t2p_l46_1d7e83e9bb_18._value if not local_t2p_l46_1d7e83e9bb_18._state else local_t2p_l46_1d7e83e9bb_18.get()
        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l47_e24738c294_21 = value_21
        value_23 = local_t2p_l47_e24738c294_21
        value_24 = value_23
        value_25 = value_20.capacity
        try:
            value_20.cells.append(_Cell(value_24))
            value_26 = len(value_20.cells)
            value_20.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
            if value_20.capacity != value_25:
                value_20.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_27 = local_t2p_l46_1d7e83e9bb_18
        value_28 = local_t2p_l42_cf6373f4d7_2
        value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_27, value_28, True)
        value_30 = local_t2p_l46_1d7e83e9bb_18
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_31, True)
        value_33 = value_32
        return value_33
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1 = False
def fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
        local_t2p_l49_dfa465f779_1 = local_t2p_l49_dfa465f779_1._value if not local_t2p_l49_dfa465f779_1._state else local_t2p_l49_dfa465f779_1.get()
        local_t2p_l50_a93244f920_2 = local_t2p_l50_a93244f920_2._value if not local_t2p_l50_a93244f920_2._state else local_t2p_l50_a93244f920_2.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_service_ts_t2p_call_34_084d7316e1 = True
    try:
        value_4 = local_t2p_l48_6e13c3f6c3_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l49_dfa465f779_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l50_a93244f920_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_8, 0.0, True)
        value_10 = fn_vendor_cordis_src_service_ts_t2p_method__9f6c8b1139(state, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4 = False
def fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b692c8740207, unit_b9f644c79035, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from harness._translated.units.vendor.cordis.src import context_e0bdbf8e4b as unit_b9f644c79035
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4 = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "values", False, True)
        local_t2p_l53_5fc9cb59f5_3 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "intercept", True, True)
        local_t2p_l54_0591951947_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l55_88de113ff7_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "merge", False, True)
        local_t2p_l56_3eec12e389_9 = value_9
        value_11 = local_t2p_l53_5fc9cb59f5_3
        value_12 = _Vector([], 0)
        local_t2p_l57_b6d032597d_12 = _Cell(value_12)
        value_14 = local_t2p_l57_b6d032597d_12
        value_15 = value_14
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_15, True)
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_16, True)
        value_18 = local_t2p_l54_0591951947_5
        value_19 = local_t2p_l52_4223434bf1_1
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "ctx", True)
        value_21 = state.global_vendor_cordis_src_context_ts_t2p_module__72920843d9
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_21, "Context", "Context", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "intercept", True)
        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_24, True)
        while True:
            value_26 = local_t2p_l54_0591951947_5
            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
            value_28 = local_t2p_l52_4223434bf1_1
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "name", True)
            value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_29, True)
            value_31 = value_30
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_27, value_32, True)
            value_34 = value_33
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
            value_37 = value_36
            if not value_37:
                break
            try:
                value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l58_6c79e4146d_38 = value_38
                value_40 = local_t2p_l58_6c79e4146d_38
                value_41 = "hasOwn"
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
                local_t2p_l59_1390630493_43 = value_43
                value_45 = local_t2p_l58_6c79e4146d_38
                value_46 = local_t2p_l59_1390630493_43
                value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
                local_t2p_l60_9f8a8b22eb_47 = value_47
                value_49 = local_t2p_l60_9f8a8b22eb_47
                value_50 = local_t2p_l58_6c79e4146d_38
                value_51 = local_t2p_l59_1390630493_43
                value_52 = local_t2p_l54_0591951947_5
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
                value_54 = _Cell(value_53)
                value_55 = local_t2p_l52_4223434bf1_1
                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "name", True)
                value_57 = _Cell(value_56)
                value_58 = _Vector([value_54, value_57], 2)
                local_t2p_l61_2f58a2b6a6_58 = _Cell(value_58)
                value_60 = local_t2p_l61_2f58a2b6a6_58
                value_61 = value_60
                value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_61, True)
                value_63 = value_62
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
                if value_64:
                    value_65 = local_t2p_l53_5fc9cb59f5_3
                    value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
                    local_t2p_l62_b3013a9588_66 = value_66
                    value_68 = local_t2p_l62_b3013a9588_66
                    value_69 = "unshift"
                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                    value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_68, value_70, True)
                    local_t2p_l63_db453540ac_71 = value_71
                    value_73 = local_t2p_l62_b3013a9588_66
                    value_74 = local_t2p_l63_db453540ac_71
                    value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_73, value_74, True)
                    local_t2p_l64_adcd6ff785_75 = value_75
                    value_77 = local_t2p_l64_adcd6ff785_75
                    value_78 = local_t2p_l62_b3013a9588_66
                    value_79 = local_t2p_l63_db453540ac_71
                    value_80 = local_t2p_l54_0591951947_5
                    value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
                    value_82 = local_t2p_l52_4223434bf1_1
                    value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "name", True)
                    value_84 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_81, value_83, True)
                    value_85 = _Cell(value_84)
                    value_86 = _Vector([value_85], 1)
                    local_t2p_l65_f9c133897b_86 = _Cell(value_86)
                    value_88 = local_t2p_l65_f9c133897b_86
                    value_89 = value_88
                    value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_77, value_78, value_79, value_89, True)
                    value_91 = value_90
                else:
                    pass
                value_92 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l66_5e235f308e_92 = value_92
                value_94 = local_t2p_l66_5e235f308e_92
                value_95 = "getPrototypeOf"
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_94, value_96, True)
                local_t2p_l67_c324e1f797_97 = value_97
                value_99 = local_t2p_l66_5e235f308e_92
                value_100 = local_t2p_l67_c324e1f797_97
                value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_99, value_100, True)
                local_t2p_l68_7c1e8a52bd_101 = value_101
                value_103 = local_t2p_l68_7c1e8a52bd_101
                value_104 = local_t2p_l66_5e235f308e_92
                value_105 = local_t2p_l67_c324e1f797_97
                value_106 = local_t2p_l54_0591951947_5
                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
                value_108 = _Cell(value_107)
                value_109 = _Vector([value_108], 1)
                local_t2p_l69_b7c6e616fa_109 = _Cell(value_109)
                value_111 = local_t2p_l69_b7c6e616fa_109
                value_112 = value_111
                value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_103, value_104, value_105, value_112, True)
                value_114 = value_113
                local_t2p_l70_df915044d4_114 = value_114
                value_116 = local_t2p_l54_0591951947_5
                value_117 = local_t2p_l70_df915044d4_114
                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_116, value_117, True)
                value_119 = local_t2p_l70_df915044d4_114
                value_120 = value_119
                value_121 = value_120
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_122 = local_t2p_l55_88de113ff7_7
        value_123 = state.global_vendor_cordis_src_reflect_ts_t2p_module__b1f2e03062
        value_123 = value_123._value if not value_123._state else value_123.get()
        value_124 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_123, "locate", "locate", True)
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_126 = local_t2p_l52_4223434bf1_1
        value_127 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_127 = value_127._value if not value_127._state else value_127.get()
        value_128 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_127, "symbols", "symbols", True)
        value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_128, "caller", True)
        value_130 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_126, value_129, True)
        local_t2p_l71_410ee583b3_130 = value_130
        value_132 = local_t2p_l71_410ee583b3_130
        value_133 = value_132.tag
        value_134 = value_133 == 0
        value_135 = value_134
        if not value_134:
            value_136 = local_t2p_l71_410ee583b3_130
            value_137 = value_136.tag
            value_138 = value_137 == 1
            value_135 = value_138
        if value_135:
            value_140 = local_t2p_l52_4223434bf1_1
            value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, "ctx", True)
            value_139 = value_141
        else:
            value_142 = local_t2p_l71_410ee583b3_130
            value_139 = value_142
        value_143 = value_139
        value_144 = _Cell(value_143)
        value_145 = local_t2p_l52_4223434bf1_1
        value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_145, "name", True)
        value_147 = _Cell(value_146)
        value_148 = _Vector([value_144, value_147], 2)
        local_t2p_l72_8a8b358134_148 = _Cell(value_148)
        value_150 = local_t2p_l72_8a8b358134_148
        value_151 = value_150
        value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_124, value_125, value_151, "locate", True, True)
        local_t2p_l73_0c46b7f83c_152 = value_152
        value_154 = local_t2p_l73_0c46b7f83c_152
        value_155 = value_154.tag
        value_156 = value_155 == 0
        value_157 = value_156
        if not value_156:
            value_158 = local_t2p_l73_0c46b7f83c_152
            value_159 = value_158.tag
            value_160 = value_159 == 1
            value_157 = value_160
        if value_157:
            value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_161 = value_162
        else:
            value_163 = local_t2p_l73_0c46b7f83c_152
            value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, "fiber", True)
            local_t2p_l74_dfd2936577_164 = value_164
            value_166 = local_t2p_l74_dfd2936577_164
            value_167 = value_166.tag
            value_168 = value_167 == 0
            value_169 = value_168
            if not value_168:
                value_170 = local_t2p_l74_dfd2936577_164
                value_171 = value_170.tag
                value_172 = value_171 == 1
                value_169 = value_172
            if value_169:
                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_173 = value_174
            else:
                value_175 = local_t2p_l74_dfd2936577_164
                value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_175, "inject", True)
                value_177 = local_t2p_l52_4223434bf1_1
                value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_177, "name", True)
                value_179 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_176, value_178, True)
                value_173 = value_179
            value_180 = value_173
            value_161 = value_180
        value_181 = value_161
        value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_122, value_181, True)
        value_183 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_183 = value_183._value if not value_183._state else value_183.get()
        value_184 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_183, "isNullable", "isNullable", True)
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_186 = local_t2p_l55_88de113ff7_7
        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186, True)
        value_188 = _Cell(value_187)
        value_189 = _Vector([value_188], 1)
        local_t2p_l75_8904cfc5f1_189 = _Cell(value_189)
        value_191 = local_t2p_l75_8904cfc5f1_189
        value_192 = value_191
        value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_184, value_185, value_192, "isNullable", True, True)
        value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_193, True)
        value_195 = not (value_194)
        value_196 = value_195
        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_196,))
        value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_197, True)
        if value_198:
            value_199 = local_t2p_l53_5fc9cb59f5_3
            value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199, True)
            local_t2p_l76_7abea40ec6_200 = value_200
            value_202 = local_t2p_l76_7abea40ec6_200
            value_203 = "unshift"
            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
            value_205 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_202, value_204, True)
            local_t2p_l77_93acd82ba8_205 = value_205
            value_207 = local_t2p_l76_7abea40ec6_200
            value_208 = local_t2p_l77_93acd82ba8_205
            value_209 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_207, value_208, True)
            local_t2p_l78_74f2c69a00_209 = value_209
            value_211 = local_t2p_l78_74f2c69a00_209
            value_212 = local_t2p_l76_7abea40ec6_200
            value_213 = local_t2p_l77_93acd82ba8_205
            value_214 = local_t2p_l55_88de113ff7_7
            value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214, True)
            value_216 = _Cell(value_215)
            value_217 = _Vector([value_216], 1)
            local_t2p_l79_e582939d8a_217 = _Cell(value_217)
            value_219 = local_t2p_l79_e582939d8a_217
            value_220 = value_219
            value_221 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_211, value_212, value_213, value_220, True)
            value_222 = value_221
        else:
            pass
        value_223 = local_t2p_l56_3eec12e389_9
        value_224 = local_t2p_l52_4223434bf1_1
        value_225 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_225 = value_225._value if not value_225._state else value_225.get()
        value_226 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_225, "symbols", "symbols", True)
        value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_226, "mergeIntercept", True)
        value_228 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_224, value_227, True)
        local_t2p_l80_57d75c6e32_228 = value_228
        value_230 = local_t2p_l80_57d75c6e32_228
        value_231 = value_230.tag
        value_232 = value_231 == 0
        value_233 = value_232
        if not value_232:
            value_234 = local_t2p_l80_57d75c6e32_228
            value_235 = value_234.tag
            value_236 = value_235 == 1
            value_233 = value_236
        if value_233:
            value_238 = local_t2p_l51_495981ac44_0
            value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_238, "Service", True)
            value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_239, "prototype", True)
            value_241 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_241 = value_241._value if not value_241._state else value_241.get()
            value_242 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_241, "symbols", "symbols", True)
            value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_242, "mergeIntercept", True)
            value_244 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_240, value_243, True)
            value_237 = value_244
        else:
            value_245 = local_t2p_l80_57d75c6e32_228
            value_237 = value_245
        value_246 = value_237
        value_247 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_223, value_246, True)
        value_248 = local_t2p_l56_3eec12e389_9
        value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248, True)
        local_t2p_l81_ac80d6242e_249 = value_249
        value_251 = local_t2p_l81_ac80d6242e_249
        value_252 = "apply"
        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
        value_254 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_251, value_253, True)
        local_t2p_l82_620cd159b2_254 = value_254
        value_256 = local_t2p_l81_ac80d6242e_249
        value_257 = local_t2p_l82_620cd159b2_254
        value_258 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_256, value_257, True)
        local_t2p_l83_8862fa430a_258 = value_258
        value_260 = local_t2p_l83_8862fa430a_258
        value_261 = local_t2p_l81_ac80d6242e_249
        value_262 = local_t2p_l82_620cd159b2_254
        value_263 = local_t2p_l52_4223434bf1_1
        value_264 = _Cell(value_263)
        value_265 = local_t2p_l53_5fc9cb59f5_3
        value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265, True)
        value_267 = _Cell(value_266)
        value_268 = _Vector([value_264, value_267], 2)
        local_t2p_l84_b80febd6a6_268 = _Cell(value_268)
        value_270 = local_t2p_l84_b80febd6a6_268
        value_271 = value_270
        value_272 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_260, value_261, value_262, value_271, True)
        value_273 = value_272
        return value_273
        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_274
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_38_fccaa2f739"
    if not _by_value:
        local_t2p_l85_d19e62c43f_0 = local_t2p_l85_d19e62c43f_0._value if not local_t2p_l85_d19e62c43f_0._state else local_t2p_l85_d19e62c43f_0.get()
        local_t2p_l86_e42fdd540d_1 = local_t2p_l86_e42fdd540d_1._value if not local_t2p_l86_e42fdd540d_1._state else local_t2p_l86_e42fdd540d_1.get()
    try:
        value_4 = local_t2p_l85_d19e62c43f_0
        value_5 = local_t2p_l86_e42fdd540d_1
        value_6 = fn_vendor_cordis_src_service_ts_t2p_method__1c5b831af4(state, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c = False
def fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c"
    if not _by_value:
        local_t2p_l89_8ab40717a2_1 = local_t2p_l89_8ab40717a2_1._value if not local_t2p_l89_8ab40717a2_1._state else local_t2p_l89_8ab40717a2_1.get()
        local_t2p_l90_7eadb0def4_2 = local_t2p_l90_7eadb0def4_2._value if not local_t2p_l90_7eadb0def4_2._state else local_t2p_l90_7eadb0def4_2.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "constructor", True, True)
        local_t2p_l91_73f9084c56_4 = value_4
        value_6 = local_t2p_l90_7eadb0def4_2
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
        value_14 = local_t2p_l91_73f9084c56_4
        value_15 = local_t2p_l90_7eadb0def4_2
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "constructor", True)
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16, True)
        while True:
            value_18 = local_t2p_l91_73f9084c56_4
            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18, True)
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
            value_21 = value_20
            if not value_21:
                break
            try:
                value_22 = local_t2p_l91_73f9084c56_4
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "prototype", True)
                local_t2p_l92_887e886a3b_24 = value_24
                value_26 = local_t2p_l92_887e886a3b_24
                value_27 = value_26.tag
                value_28 = value_27 == 0
                value_29 = value_28
                if not value_28:
                    value_30 = local_t2p_l92_887e886a3b_24
                    value_31 = value_30.tag
                    value_32 = value_31 == 1
                    value_29 = value_32
                if value_29:
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_33 = value_34
                else:
                    value_35 = local_t2p_l92_887e886a3b_24
                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "constructor", True)
                    value_33 = value_36
                value_37 = value_33
                local_t2p_l93_bae8f70828_37 = value_37
                value_39 = local_t2p_l91_73f9084c56_4
                value_40 = local_t2p_l93_bae8f70828_37
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_39, value_40, True)
                value_42 = local_t2p_l93_bae8f70828_37
                value_43 = value_42
                value_44 = value_43
                value_45 = local_t2p_l91_73f9084c56_4
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
                value_47 = local_t2p_l89_8ab40717a2_1
                value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_46, value_47, True)
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
                if value_51:
                    value_52 = True
                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                    return value_53
                else:
                    pass
                value_54 = local_t2p_l91_73f9084c56_4
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_54, "constructor", True)
                local_t2p_l94_457d2acd90_55 = value_55
                value_57 = local_t2p_l94_457d2acd90_55
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
                if value_58:
                    value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                    local_t2p_l95_83189293b8_60 = value_60
                    value_62 = local_t2p_l95_83189293b8_60
                    value_63 = "getPrototypeOf"
                    value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                    value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
                    local_t2p_l96_15cb31a92e_65 = value_65
                    value_67 = local_t2p_l95_83189293b8_60
                    value_68 = local_t2p_l96_15cb31a92e_65
                    value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
                    local_t2p_l97_710aa6b62f_69 = value_69
                    value_71 = local_t2p_l97_710aa6b62f_69
                    value_72 = local_t2p_l95_83189293b8_60
                    value_73 = local_t2p_l96_15cb31a92e_65
                    value_74 = local_t2p_l91_73f9084c56_4
                    value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74, True)
                    value_76 = _Cell(value_75)
                    value_77 = _Vector([value_76], 1)
                    local_t2p_l98_fb80d8a83a_77 = _Cell(value_77)
                    value_79 = local_t2p_l98_fb80d8a83a_77
                    value_80 = value_79
                    value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_80, True)
                    value_82 = value_81
                    local_t2p_l99_92f082e013_82 = value_82
                    value_84 = local_t2p_l91_73f9084c56_4
                    value_85 = local_t2p_l99_92f082e013_82
                    value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_84, value_85, True)
                    value_87 = local_t2p_l99_92f082e013_82
                    value_88 = value_87
                    value_59 = value_88
                else:
                    value_89 = local_t2p_l94_457d2acd90_55
                    value_59 = value_89
                value_90 = value_59
                value_91 = value_90
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_92 = False
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
        return value_93
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_94
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593 = False
def fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593"
    if not _by_value:
        local_t2p_l100_b145b592de_0 = local_t2p_l100_b145b592de_0._value if not local_t2p_l100_b145b592de_0._state else local_t2p_l100_b145b592de_0.get()
        local_t2p_l101_11840e347f_1 = local_t2p_l101_11840e347f_1._value if not local_t2p_l101_11840e347f_1._state else local_t2p_l101_11840e347f_1.get()
        local_t2p_l102_cfdbf1cea5_2 = local_t2p_l102_cfdbf1cea5_2._value if not local_t2p_l102_cfdbf1cea5_2._state else local_t2p_l102_cfdbf1cea5_2.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_service_ts_t2p_call_44_d959275593 = True
    try:
        value_4 = local_t2p_l100_b145b592de_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l101_11840e347f_1
        value_7 = local_t2p_l102_cfdbf1cea5_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = fn_vendor_cordis_src_service_ts_t2p_method__74c6b7bd6c(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582 = False
def fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3, local_t2p_l107_4e12ac27c8_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582"
    if not _by_value:
        local_t2p_l104_7e36effbcb_1 = local_t2p_l104_7e36effbcb_1._value if not local_t2p_l104_7e36effbcb_1._state else local_t2p_l104_7e36effbcb_1.get()
        local_t2p_l105_94afa48e74_2 = local_t2p_l105_94afa48e74_2._value if not local_t2p_l105_94afa48e74_2._state else local_t2p_l105_94afa48e74_2.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582 = True
    try:
        value_6 = local_t2p_l104_7e36effbcb_1
        value_7 = local_t2p_l105_94afa48e74_2
        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_6, "ctx", value_7, True)
        value_9 = local_t2p_l104_7e36effbcb_1
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_9, "name", value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "self", True, True)
        local_t2p_l108_d9cd7b3475_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tracker", False, True)
        local_t2p_l109_9cb708f1bd_14 = value_14
        value_16 = local_t2p_l106_ce297db04e_3._value if not local_t2p_l106_ce297db04e_3._state else local_t2p_l106_ce297db04e_3.get()
        local_t2p_l110_ea352cdc7a_16 = value_16
        value_18 = local_t2p_l110_ea352cdc7a_16
        value_19 = value_18.tag
        value_20 = value_19 == 0
        value_21 = value_20
        if not value_20:
            value_22 = local_t2p_l110_ea352cdc7a_16
            value_23 = value_22.tag
            value_24 = value_23 == 1
            value_21 = value_24
        if value_21:
            value_26 = local_t2p_l104_7e36effbcb_1
            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "constructor", True)
            value_28 = "provide"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_27, value_29, True)
            local_t2p_l111_90fcc95819_30 = value_30
            value_32 = local_t2p_l111_90fcc95819_30
            local_t2p_l106_ce297db04e_3._value = value_32
            local_t2p_l106_ce297db04e_3._state = 0
            value_33 = local_t2p_l111_90fcc95819_30
            value_34 = value_33
            value_25 = value_34
        else:
            value_35 = local_t2p_l110_ea352cdc7a_16
            value_25 = value_35
        value_36 = value_25
        value_37 = value_36
        value_38 = local_t2p_l106_ce297db04e_3._value if not local_t2p_l106_ce297db04e_3._state else local_t2p_l106_ce297db04e_3.get()
        value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_38, True)
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = "string"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_41, value_43, True)
        value_45 = value_44
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_48 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_48 = value_48._value if not value_48._state else value_48.get()
            value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_48, "normalizeServiceName", "normalizeServiceName", True)
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_51 = local_t2p_l106_ce297db04e_3._value if not local_t2p_l106_ce297db04e_3._state else local_t2p_l106_ce297db04e_3.get()
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_52], 1)
            local_t2p_l112_d2555c70f0_53 = _Cell(value_53)
            value_55 = local_t2p_l112_d2555c70f0_53
            value_56 = value_55
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_56, "normalizeServiceName", True, True)
            local_t2p_l113_2af19f2002_57 = value_57
            value_59 = local_t2p_l113_2af19f2002_57
            local_t2p_l106_ce297db04e_3._value = value_59
            local_t2p_l106_ce297db04e_3._state = 0
            value_60 = local_t2p_l113_2af19f2002_57
            value_61 = value_60
            value_62 = value_61
        else:
            pass
        value_63 = local_t2p_l108_d9cd7b3475_12
        value_64 = local_t2p_l104_7e36effbcb_1
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_64, True)
        value_66 = local_t2p_l109_9cb708f1bd_14
        value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l114_c1b047f1d0_67 = value_67
        value_69 = local_t2p_l114_c1b047f1d0_67
        value_70 = local_t2p_l106_ce297db04e_3._value if not local_t2p_l106_ce297db04e_3._state else local_t2p_l106_ce297db04e_3.get()
        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "associate", value_70, True)
        value_72 = local_t2p_l114_c1b047f1d0_67
        value_73 = "ctx"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "property", value_74, True)
        value_76 = local_t2p_l114_c1b047f1d0_67
        value_77 = value_76
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_77, True)
        value_79 = local_t2p_l108_d9cd7b3475_12
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
        value_81 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_81 = value_81._value if not value_81._state else value_81.get()
        value_82 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_81, "symbols", "symbols", True)
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "invoke", True)
        value_84 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_80, value_83, True)
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_86 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_86 = value_86._value if not value_86._state else value_86.get()
            value_87 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_86, "createCallable", "createCallable", True)
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_89 = local_t2p_l106_ce297db04e_3._value if not local_t2p_l106_ce297db04e_3._state else local_t2p_l106_ce297db04e_3.get()
            value_90 = _Cell(value_89)
            value_91 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_91 = value_91._value if not value_91._state else value_91.get()
            value_92 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_91, "joinPrototype", "joinPrototype", True)
            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_94 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l115_7d3eede67d_94 = value_94
            value_96 = local_t2p_l115_7d3eede67d_94
            value_97 = "getPrototypeOf"
            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
            value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_96, value_98, True)
            local_t2p_l116_1b5eaeac14_99 = value_99
            value_101 = local_t2p_l115_7d3eede67d_94
            value_102 = local_t2p_l116_1b5eaeac14_99
            value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_101, value_102, True)
            local_t2p_l117_eddef7ff3e_103 = value_103
            value_105 = local_t2p_l117_eddef7ff3e_103
            value_106 = local_t2p_l115_7d3eede67d_94
            value_107 = local_t2p_l116_1b5eaeac14_99
            value_108 = local_t2p_l104_7e36effbcb_1
            value_109 = _Cell(value_108)
            value_110 = _Vector([value_109], 1)
            local_t2p_l118_0f6ac37989_110 = _Cell(value_110)
            value_112 = local_t2p_l118_0f6ac37989_110
            value_113 = value_112
            value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_105, value_106, value_107, value_113, True)
            value_115 = value_114
            value_116 = _Cell(value_115)
            value_117 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Function", True, True)
            value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, "prototype", True)
            value_119 = _Cell(value_118)
            value_120 = _Vector([value_116, value_119], 2)
            local_t2p_l119_ee62bc8e3f_120 = _Cell(value_120)
            value_122 = local_t2p_l119_ee62bc8e3f_120
            value_123 = value_122
            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_92, value_93, value_123, "joinPrototype", True, True)
            value_125 = _Cell(value_124)
            value_126 = local_t2p_l109_9cb708f1bd_14
            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
            value_128 = _Cell(value_127)
            value_129 = _Vector([value_90, value_125, value_128], 3)
            local_t2p_l120_83e9545801_129 = _Cell(value_129)
            value_131 = local_t2p_l120_83e9545801_129
            value_132 = value_131
            value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_87, value_88, value_132, "createCallable", True, True)
            local_t2p_l121_e79894b9e9_133 = value_133
            value_135 = local_t2p_l108_d9cd7b3475_12
            value_136 = local_t2p_l121_e79894b9e9_133
            value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_135, value_136, True)
            value_138 = local_t2p_l121_e79894b9e9_133
            value_139 = value_138
            value_140 = value_139
        else:
            pass
        value_141 = local_t2p_l108_d9cd7b3475_12
        value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141, True)
        local_t2p_l122_6062ad4e09_142 = value_142
        value_144 = "ctx"
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        local_t2p_l123_b768544202_145 = value_145
        value_147 = local_t2p_l105_94afa48e74_2
        local_t2p_l124_90f030d837_147 = value_147
        value_149 = local_t2p_l122_6062ad4e09_142
        value_150 = local_t2p_l123_b768544202_145
        value_151 = local_t2p_l124_90f030d837_147
        value_152 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_149, value_150, value_151, True, True)
        value_153 = local_t2p_l124_90f030d837_147
        value_154 = value_153
        value_155 = value_154
        value_156 = local_t2p_l108_d9cd7b3475_12
        value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156, True)
        local_t2p_l125_dfc203f750_157 = value_157
        value_159 = "name"
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
        local_t2p_l126_a538c967b7_160 = value_160
        value_162 = local_t2p_l106_ce297db04e_3._value if not local_t2p_l106_ce297db04e_3._state else local_t2p_l106_ce297db04e_3.get()
        local_t2p_l127_ca7e0756c7_162 = value_162
        value_164 = local_t2p_l125_dfc203f750_157
        value_165 = local_t2p_l126_a538c967b7_160
        value_166 = local_t2p_l127_ca7e0756c7_162
        value_167 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_164, value_165, value_166, True, True)
        value_168 = local_t2p_l127_ca7e0756c7_162
        value_169 = value_168
        value_170 = value_169
        value_171 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_171 = value_171._value if not value_171._state else value_171.get()
        value_172 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_171, "defineProperty", "defineProperty", True)
        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_174 = local_t2p_l108_d9cd7b3475_12
        value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174, True)
        value_176 = _Cell(value_175)
        value_177 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_177 = value_177._value if not value_177._state else value_177.get()
        value_178 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_177, "symbols", "symbols", True)
        value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, "tracker", True)
        value_180 = _Cell(value_179)
        value_181 = local_t2p_l109_9cb708f1bd_14
        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181, True)
        value_183 = _Cell(value_182)
        value_184 = _Vector([value_176, value_180, value_183], 3)
        local_t2p_l128_3a025aedb1_184 = _Cell(value_184)
        value_186 = local_t2p_l128_3a025aedb1_184
        value_187 = value_186
        value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_172, value_173, value_187, "defineProperty", True, True)
        value_189 = local_t2p_l108_d9cd7b3475_12
        value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189, True)
        value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_190, "ctx", True)
        value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_191, "reflect", True)
        local_t2p_l129_56603719a4_192 = value_192
        value_194 = local_t2p_l129_56603719a4_192
        value_195 = "provide"
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
        value_197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_194, value_196, True)
        local_t2p_l130_57da4bd172_197 = value_197
        value_199 = local_t2p_l129_56603719a4_192
        value_200 = local_t2p_l130_57da4bd172_197
        value_201 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_199, value_200, True)
        local_t2p_l131_8161343142_201 = value_201
        value_203 = local_t2p_l131_8161343142_201
        value_204 = local_t2p_l129_56603719a4_192
        value_205 = local_t2p_l130_57da4bd172_197
        value_206 = local_t2p_l106_ce297db04e_3._value if not local_t2p_l106_ce297db04e_3._state else local_t2p_l106_ce297db04e_3.get()
        value_207 = _Cell(value_206)
        value_208 = local_t2p_l108_d9cd7b3475_12
        value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208, True)
        value_210 = _Cell(value_209)
        value_211 = local_t2p_l104_7e36effbcb_1
        value_212 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_212 = value_212._value if not value_212._state else value_212.get()
        value_213 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_212, "symbols", "symbols", True)
        value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_213, "check", True)
        value_215 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_211, value_214, True)
        value_216 = _Cell(value_215)
        value_217 = _Vector([value_207, value_210, value_216], 3)
        local_t2p_l132_5f21fb8a24_217 = _Cell(value_217)
        value_219 = local_t2p_l132_5f21fb8a24_217
        value_220 = value_219
        value_221 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_203, value_204, value_205, value_220, True)
        value_222 = value_221
        value_223 = local_t2p_l108_d9cd7b3475_12
        value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223, True)
        return value_224
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_225
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634 = False
def fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2, local_t2p_l136_ae846fa7aa_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_0 = local_t2p_l133_93c8fd8dd5_0._value if not local_t2p_l133_93c8fd8dd5_0._state else local_t2p_l133_93c8fd8dd5_0.get()
        local_t2p_l134_a802cd0be7_1 = local_t2p_l134_a802cd0be7_1._value if not local_t2p_l134_a802cd0be7_1._state else local_t2p_l134_a802cd0be7_1.get()
        local_t2p_l135_096085a258_2 = local_t2p_l135_096085a258_2._value if not local_t2p_l135_096085a258_2._state else local_t2p_l135_096085a258_2.get()
        local_t2p_l136_ae846fa7aa_3 = local_t2p_l136_ae846fa7aa_3._value if not local_t2p_l136_ae846fa7aa_3._state else local_t2p_l136_ae846fa7aa_3.get()
    global _linked_fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_service_ts_t2p_constru_3a228f5634 = True
    try:
        value_5 = local_t2p_l133_93c8fd8dd5_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l134_a802cd0be7_1
        value_8 = local_t2p_l135_096085a258_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l135_096085a258_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l136_ae846fa7aa_3
        value_14 = _Cell(value_13)
        value_15 = fn_vendor_cordis_src_service_ts_t2p_ctor_48_6859c79582(state, value_6, value_7, value_9, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cordis_src_service_ts_t2p_module__e93b1f9fe7(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__e93b1f9fe7"
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_export__e0b53ea501"
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_service_ts_Service_498_0ed31409b8
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f = False
def fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f(state) -> None:
    "Generated function: fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f"
    global _linked_fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f = True
    try:
        value_1 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__dfbb644841), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__e985dcc6fe), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__6d4687dbcf), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_cordis_src_service_ts_t2p_module__b732360b06(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_cordis_src_service_ts_t2p_module__b732360b06, invoke, clone, state._function_code(fn_vendor_cordis_src_service_ts_t2p_module__b732360b06), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cordis_src_service_ts_t2p_module__959d936dbe
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cordis/src/service.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_Service_498_044be01ccc = False
def fn_vendor_cordis_src_service_ts_Service_498_044be01ccc(state):
    "Generated function: fn_vendor_cordis_src_service_ts_Service_498_044be01ccc"
    global _linked_fn_vendor_cordis_src_service_ts_Service_498_044be01ccc, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_Service_498_044be01ccc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_Service_498_044be01ccc = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Service", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c = False
def fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c(state):
    "Generated function: fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c"
    global _linked_fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_service_ts_t2p_module__f2f4dc818c = True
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

def fn_vendor_cordis_src_service_ts__initializa_c33ef41d54(state) -> None:
    "Generated function: fn_vendor_cordis_src_service_ts__initializa_c33ef41d54"
    try:
        value_1 = fn_vendor_cordis_src_service_ts__initializa_5f15c4c12f(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
