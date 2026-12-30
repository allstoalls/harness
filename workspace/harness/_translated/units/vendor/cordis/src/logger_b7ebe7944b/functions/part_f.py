# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff = False
def fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff(state) -> None:
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff"
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff, unit_218395ffc2aa, unit_232313f05355, unit_276400ce220d, unit_360b8c955253, unit_3d0c4d3b503e, unit_442f0345e603, unit_4d89f1d7a209, unit_51fda80c043a, unit_5277b7643e3c, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8072cb8ae5db, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cf188636877f, unit_d79bc5f7d0bd, unit_e452c0ea81a7, unit_ebcdcb486816, unit_f2361ae0656e, unit_f50538ca2d77, unit_f5cfba8240aa, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff:
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_4 as unit_218395ffc2aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import logger_b7ebe7944b as unit_276400ce220d
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_9 as unit_360b8c955253
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_a as unit_442f0345e603
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_e as unit_5277b7643e3c
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_d as unit_e452c0ea81a7
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_2 as unit_ebcdcb486816
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_6 as unit_f2361ae0656e
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_0 as unit_f50538ca2d77
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_1 as unit_f5cfba8240aa
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_module_b_fa88b3a4ff = True
    try:
        value_1 = state.global_vendor_cordis_src_logger_ts_defaultForma_cfbddf59f9
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l10_bfb1783f2d_2 = value_2
        value_4 = local_t2p_l10_bfb1783f2d_2
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0, invoke, clone, state._function_code(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_136_bbbcd4b8a0), (state, ))
        value_6 = value_5()
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "s", 1.0, "", False, True, value_6, True)
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, "s", value_7, True)
        value_9 = local_t2p_l10_bfb1783f2d_2
        def value_10():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_10()
            return _Function(unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3, invoke, clone, state._function_code(unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3), (state, ))
        value_11 = value_10()
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "d", 1.0, "", False, True, value_11, True)
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "d", value_12, True)
        value_14 = local_t2p_l10_bfb1783f2d_2
        def value_15():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_442f0345e603.fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_15()
            return _Function(unit_442f0345e603.fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47, invoke, clone, state._function_code(unit_442f0345e603.fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47), (state, ))
        value_16 = value_15()
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "i", 1.0, "", False, True, value_16, True)
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "i", value_17, True)
        value_19 = local_t2p_l10_bfb1783f2d_2
        def value_20():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e452c0ea81a7.fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_20()
            return _Function(unit_e452c0ea81a7.fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845, invoke, clone, state._function_code(unit_e452c0ea81a7.fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845), (state, ))
        value_21 = value_20()
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "f", 1.0, "", False, True, value_21, True)
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_19, "f", value_22, True)
        value_24 = local_t2p_l10_bfb1783f2d_2
        def value_25():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_25()
            return _Function(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b, invoke, clone, state._function_code(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_151_0a17c5b31b), (state, ))
        value_26 = value_25()
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "o", 1.0, "", False, True, value_26, True)
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "o", value_27, True)
        value_29 = local_t2p_l10_bfb1783f2d_2
        def value_30():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f50538ca2d77.fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_30()
            return _Function(unit_f50538ca2d77.fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b, invoke, clone, state._function_code(unit_f50538ca2d77.fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b), (state, ))
        value_31 = value_30()
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "O", 1.0, "", False, True, value_31, True)
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "O", value_32, True)
        value_34 = local_t2p_l10_bfb1783f2d_2
        def value_35():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_35()
            return _Function(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916, invoke, clone, state._function_code(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_159_957650b916), (state, ))
        value_36 = value_35()
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "c", 0.0, "", False, True, value_36, True)
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "c", value_37, True)
        value_39 = local_t2p_l10_bfb1783f2d_2
        def value_40():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_40()
            return _Function(unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697, invoke, clone, state._function_code(unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_call_161_8b13c6a697), (state, ))
        value_41 = value_40()
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "C", 3.0, "", False, True, value_41, True)
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_39, "C", value_42, True)
        value_44 = local_t2p_l10_bfb1783f2d_2
        value_45 = value_44
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_45, True)
        value_47 = state.global_vendor_cordis_src_logger_ts_Logger_2532__5d7658f5c6
        value_47 = value_47._value if not value_47._state else value_47.get()
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Logger", False, True)
        local_t2p_l11_3de17e38ad_48 = value_48
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l12_ce5cecb714_50 = value_50
        value_52 = local_t2p_l11_3de17e38ad_48
        value_53 = _Cell(value_52)
        def value_54(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_55 = capture0._value if not capture0._state else capture0.get()
                value_56 = _Cell(value_55)
                return value_54(value_56)
            return _Function(unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea, invoke, clone, state._function_code(unit_f2361ae0656e.fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea), (state, capture0,))
        value_57 = value_54(value_53)
        value_58 = local_t2p_l12_ce5cecb714_50
        value_59 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "Logger", value_57, value_58, True)
        local_t2p_l13_7c5e0b83ce_59 = value_59
        value_61 = local_t2p_l13_7c5e0b83ce_59
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "prototype", True)
        local_t2p_l14_1e0578a88a_62 = value_62
        value_64 = local_t2p_l13_7c5e0b83ce_59
        value_65 = local_t2p_l11_3de17e38ad_48
        value_66 = _Cell(value_65)
        def value_67(capture0):
            def invoke(argument1, argument2):
                return unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _Cell(value_68)
                return value_67(value_69)
            return _Function(unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d, invoke, clone, state._function_code(unit_360b8c955253.fn_vendor_cordis_src_logger_ts_t2p_call_255_41af99281d), (state, capture0,))
        value_70 = value_67(value_66)
        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "color", 3.0, value_70, True)
        value_72 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_64, "color", value_71, True)
        value_73 = local_t2p_l13_7c5e0b83ce_59
        value_74 = local_t2p_l11_3de17e38ad_48
        value_75 = _Cell(value_74)
        def value_76(capture0):
            def invoke(argument1, argument2):
                return unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_77 = capture0._value if not capture0._state else capture0.get()
                value_78 = _Cell(value_77)
                return value_76(value_78)
            return _Function(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b, invoke, clone, state._function_code(unit_f5cfba8240aa.fn_vendor_cordis_src_logger_ts_t2p_call_279_25f998072b), (state, capture0,))
        value_79 = value_76(value_75)
        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "code", 2.0, value_79, True)
        value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_73, "code", value_80, True)
        value_82 = local_t2p_l13_7c5e0b83ce_59
        value_83 = local_t2p_l11_3de17e38ad_48
        value_84 = _Cell(value_83)
        def value_85(capture0):
            def invoke(argument1, argument2):
                return fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_86 = capture0._value if not capture0._state else capture0.get()
                value_87 = _Cell(value_86)
                return value_85(value_87)
            return _Function(fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d, invoke, clone, state._function_code(fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d), (state, capture0,))
        value_88 = value_85(value_84)
        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "format", 2.0, value_88, True)
        value_90 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_82, "format", value_89, True)
        value_91 = local_t2p_l14_1e0578a88a_62
        value_92 = local_t2p_l11_3de17e38ad_48
        value_93 = _Cell(value_92)
        def value_94(capture0):
            def invoke(argument1, argument2):
                return unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_95 = capture0._value if not capture0._state else capture0.get()
                value_96 = _Cell(value_95)
                return value_94(value_96)
            return _Function(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a, invoke, clone, state._function_code(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_453_cc696f8c4a), (state, capture0,))
        value_97 = value_94(value_93)
        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "_method", 2.0, value_97, True)
        value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_91, "_method", value_98, True)
        value_100 = local_t2p_l11_3de17e38ad_48
        value_101 = local_t2p_l13_7c5e0b83ce_59
        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_101, True)
        value_103 = local_t2p_l13_7c5e0b83ce_59
        value_104 = value_103
        value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_104, True)
        value_106 = state.global_vendor_cordis_src_logger_ts_c16_5572____7a17683b34
        value_106 = value_106._value if not value_106._state else value_106.get()
        value_107 = 6.0
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_107,))
        value_109 = _Cell(value_108)
        value_110 = 2.0
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_110,))
        value_112 = _Cell(value_111)
        value_113 = 3.0
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_113,))
        value_115 = _Cell(value_114)
        value_116 = 4.0
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_116,))
        value_118 = _Cell(value_117)
        value_119 = 5.0
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_119,))
        value_121 = _Cell(value_120)
        value_122 = 1.0
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_122,))
        value_124 = _Cell(value_123)
        value_125 = _Vector([value_109, value_112, value_115, value_118, value_121, value_124], 6)
        local_t2p_l15_c11a0aeb31_125 = _Cell(value_125)
        value_127 = local_t2p_l15_c11a0aeb31_125
        value_128 = value_127
        value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_128, True)
        value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_129, True)
        value_131 = state.global_vendor_cordis_src_logger_ts_c256_5679____35e8d341b7
        value_131 = value_131._value if not value_131._state else value_131.get()
        value_132 = 20.0
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_132,))
        value_134 = _Cell(value_133)
        value_135 = 21.0
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_135,))
        value_137 = _Cell(value_136)
        value_138 = 26.0
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_138,))
        value_140 = _Cell(value_139)
        value_141 = 27.0
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_141,))
        value_143 = _Cell(value_142)
        value_144 = 32.0
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_144,))
        value_146 = _Cell(value_145)
        value_147 = 33.0
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_147,))
        value_149 = _Cell(value_148)
        value_150 = 38.0
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_150,))
        value_152 = _Cell(value_151)
        value_153 = 39.0
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_153,))
        value_155 = _Cell(value_154)
        value_156 = 40.0
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_156,))
        value_158 = _Cell(value_157)
        value_159 = 41.0
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_159,))
        value_161 = _Cell(value_160)
        value_162 = 42.0
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_162,))
        value_164 = _Cell(value_163)
        value_165 = 43.0
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_165,))
        value_167 = _Cell(value_166)
        value_168 = 44.0
        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_168,))
        value_170 = _Cell(value_169)
        value_171 = 45.0
        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_171,))
        value_173 = _Cell(value_172)
        value_174 = 56.0
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_174,))
        value_176 = _Cell(value_175)
        value_177 = 57.0
        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_177,))
        value_179 = _Cell(value_178)
        value_180 = 62.0
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_180,))
        value_182 = _Cell(value_181)
        value_183 = 63.0
        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_183,))
        value_185 = _Cell(value_184)
        value_186 = 68.0
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_186,))
        value_188 = _Cell(value_187)
        value_189 = 69.0
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_189,))
        value_191 = _Cell(value_190)
        value_192 = 74.0
        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_192,))
        value_194 = _Cell(value_193)
        value_195 = 75.0
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_195,))
        value_197 = _Cell(value_196)
        value_198 = 76.0
        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_198,))
        value_200 = _Cell(value_199)
        value_201 = 77.0
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_201,))
        value_203 = _Cell(value_202)
        value_204 = 78.0
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_204,))
        value_206 = _Cell(value_205)
        value_207 = 79.0
        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_207,))
        value_209 = _Cell(value_208)
        value_210 = 80.0
        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_210,))
        value_212 = _Cell(value_211)
        value_213 = 81.0
        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_213,))
        value_215 = _Cell(value_214)
        value_216 = 92.0
        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_216,))
        value_218 = _Cell(value_217)
        value_219 = 93.0
        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_219,))
        value_221 = _Cell(value_220)
        value_222 = 98.0
        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_222,))
        value_224 = _Cell(value_223)
        value_225 = 99.0
        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_225,))
        value_227 = _Cell(value_226)
        value_228 = 112.0
        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_228,))
        value_230 = _Cell(value_229)
        value_231 = 113.0
        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_231,))
        value_233 = _Cell(value_232)
        value_234 = 129.0
        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_234,))
        value_236 = _Cell(value_235)
        value_237 = 134.0
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_237,))
        value_239 = _Cell(value_238)
        value_240 = 135.0
        value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_240,))
        value_242 = _Cell(value_241)
        value_243 = 148.0
        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_243,))
        value_245 = _Cell(value_244)
        value_246 = 149.0
        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_246,))
        value_248 = _Cell(value_247)
        value_249 = 160.0
        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_249,))
        value_251 = _Cell(value_250)
        value_252 = 161.0
        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_252,))
        value_254 = _Cell(value_253)
        value_255 = 162.0
        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_255,))
        value_257 = _Cell(value_256)
        value_258 = 163.0
        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_258,))
        value_260 = _Cell(value_259)
        value_261 = 164.0
        value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_261,))
        value_263 = _Cell(value_262)
        value_264 = 165.0
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_264,))
        value_266 = _Cell(value_265)
        value_267 = 166.0
        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_267,))
        value_269 = _Cell(value_268)
        value_270 = 167.0
        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_270,))
        value_272 = _Cell(value_271)
        value_273 = 168.0
        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_273,))
        value_275 = _Cell(value_274)
        value_276 = 169.0
        value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_276,))
        value_278 = _Cell(value_277)
        value_279 = 170.0
        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_279,))
        value_281 = _Cell(value_280)
        value_282 = 171.0
        value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_282,))
        value_284 = _Cell(value_283)
        value_285 = 172.0
        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_285,))
        value_287 = _Cell(value_286)
        value_288 = 173.0
        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_288,))
        value_290 = _Cell(value_289)
        value_291 = 178.0
        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_291,))
        value_293 = _Cell(value_292)
        value_294 = 179.0
        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_294,))
        value_296 = _Cell(value_295)
        value_297 = 184.0
        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_297,))
        value_299 = _Cell(value_298)
        value_300 = 185.0
        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_300,))
        value_302 = _Cell(value_301)
        value_303 = 196.0
        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_303,))
        value_305 = _Cell(value_304)
        value_306 = 197.0
        value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_306,))
        value_308 = _Cell(value_307)
        value_309 = 198.0
        value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_309,))
        value_311 = _Cell(value_310)
        value_312 = 199.0
        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_312,))
        value_314 = _Cell(value_313)
        value_315 = 200.0
        value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_315,))
        value_317 = _Cell(value_316)
        value_318 = 201.0
        value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_318,))
        value_320 = _Cell(value_319)
        value_321 = 202.0
        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_321,))
        value_323 = _Cell(value_322)
        value_324 = 203.0
        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_324,))
        value_326 = _Cell(value_325)
        value_327 = 204.0
        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_327,))
        value_329 = _Cell(value_328)
        value_330 = 205.0
        value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_330,))
        value_332 = _Cell(value_331)
        value_333 = 206.0
        value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_333,))
        value_335 = _Cell(value_334)
        value_336 = 207.0
        value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_336,))
        value_338 = _Cell(value_337)
        value_339 = 208.0
        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_339,))
        value_341 = _Cell(value_340)
        value_342 = 209.0
        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_342,))
        value_344 = _Cell(value_343)
        value_345 = 214.0
        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_345,))
        value_347 = _Cell(value_346)
        value_348 = 215.0
        value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_348,))
        value_350 = _Cell(value_349)
        value_351 = 220.0
        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_351,))
        value_353 = _Cell(value_352)
        value_354 = 221.0
        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_354,))
        value_356 = _Cell(value_355)
        value_357 = _Vector([value_134, value_137, value_140, value_143, value_146, value_149, value_152, value_155, value_158, value_161, value_164, value_167, value_170, value_173, value_176, value_179, value_182, value_185, value_188, value_191, value_194, value_197, value_200, value_203, value_206, value_209, value_212, value_215, value_218, value_221, value_224, value_227, value_230, value_233, value_236, value_239, value_242, value_245, value_248, value_251, value_254, value_257, value_260, value_263, value_266, value_269, value_272, value_275, value_278, value_281, value_284, value_287, value_290, value_293, value_296, value_299, value_302, value_305, value_308, value_311, value_314, value_317, value_320, value_323, value_326, value_329, value_332, value_335, value_338, value_341, value_344, value_347, value_350, value_353, value_356], 75)
        local_t2p_l16_0ee134e0ea_357 = _Cell(value_357)
        value_359 = local_t2p_l16_0ee134e0ea_357
        value_360 = value_359
        value_361 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_360, True)
        value_362 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_361, True)
        value_363 = state.global_vendor_cordis_src_logger_ts_LoggerServic_271afdca43
        value_363 = value_363._value if not value_363._state else value_363.get()
        value_364 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "LoggerService", False, True)
        local_t2p_l17_abcbcd630c_364 = value_364
        value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l18_8601e4b9fd_366 = value_366
        value_368 = local_t2p_l17_abcbcd630c_364
        value_369 = _Cell(value_368)
        def value_370(capture0):
            def invoke(argument1, argument2, argument3):
                return unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                value_371 = capture0._value if not capture0._state else capture0.get()
                value_372 = _Cell(value_371)
                return value_370(value_372)
            return _Function(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716, invoke, clone, state._function_code(unit_218395ffc2aa.fn_vendor_cordis_src_logger_ts_t2p_construc_ad3c484716), (state, capture0,))
        value_373 = value_370(value_369)
        value_374 = local_t2p_l18_8601e4b9fd_366
        value_375 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, "LoggerService", value_373, value_374, True)
        local_t2p_l19_4c1a73dcb3_375 = value_375
        value_377 = local_t2p_l19_4c1a73dcb3_375
        value_378 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_377, "prototype", True)
        local_t2p_l20_414de710bd_378 = value_378
        value_380 = local_t2p_l20_414de710bd_378
        value_381 = local_t2p_l17_abcbcd630c_364
        value_382 = _Cell(value_381)
        def value_383(capture0):
            def invoke(argument1, argument2):
                return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_384 = capture0._value if not capture0._state else capture0.get()
                value_385 = _Cell(value_384)
                return value_383(value_385)
            return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_771_d76af7a3f5), (state, capture0,))
        value_386 = value_383(value_382)
        value_387 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "exporter", 1.0, value_386, True)
        value_388 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_380, "exporter", value_387, True)
        value_389 = local_t2p_l20_414de710bd_378
        value_390 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_390 = value_390._value if not value_390._state else value_390.get()
        value_391 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_390, "symbols", "symbols", True)
        value_392 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_391, "invoke", True)
        value_393 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_392, True)
        value_394 = local_t2p_l17_abcbcd630c_364
        value_395 = _Cell(value_394)
        def value_396(capture0):
            def invoke(argument1, argument2):
                return unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_397 = capture0._value if not capture0._state else capture0.get()
                value_398 = _Cell(value_397)
                return value_396(value_398)
            return _Function(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994, invoke, clone, state._function_code(unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_call_793_9c9cae4994), (state, capture0,))
        value_399 = value_396(value_395)
        value_400 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 1.0, value_399, True)
        value_401 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_389, value_393, value_400, "method", True)
        value_402 = local_t2p_l17_abcbcd630c_364
        value_403 = local_t2p_l19_4c1a73dcb3_375
        value_404 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_402, value_403, True)
        value_405 = local_t2p_l19_4c1a73dcb3_375
        local_t2p_l21_5df930dc86_405 = value_405
        def value_407():
            value_408 = "error"
            value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_408,))
            value_410 = _Cell(value_409)
            value_411 = "info"
            value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
            value_413 = _Cell(value_412)
            value_414 = "warn"
            value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_414,))
            value_416 = _Cell(value_415)
            value_417 = "debug"
            value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
            value_419 = _Cell(value_418)
            value_420 = _Vector([value_410, value_413, value_416, value_419], 4)
            local_t2p_l22_ac72df1520_420 = _Cell(value_420)
            value_422 = local_t2p_l22_ac72df1520_420
            value_423 = value_422
            return value_423
        value_424 = value_407()
        value_425 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_424, True)
        value_426 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_425, True)
        local_t2p_l23_70c7383ef8_426 = value_426
        value_428 = local_t2p_l23_70c7383ef8_426
        value_429 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_428, 0.0, True)
        local_t2p_l24_80c640f929_429 = value_429
        value_431 = None
        try:
            try:
                def value_433():
                    nonlocal local_t2p_l24_80c640f929_429
                    while True:
                        value_434 = local_t2p_l24_80c640f929_429
                        value_435 = value_434 >= 0.0
                        value_436 = value_435
                        if not value_436:
                            break
                        try:
                            value_437 = local_t2p_l23_70c7383ef8_426
                            value_438 = local_t2p_l24_80c640f929_429
                            value_439 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_437, value_438, True)
                            value_440 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_439, True)
                            local_t2p_l25_e68f9c066f_440 = value_440
                            value_442 = local_t2p_l17_abcbcd630c_364
                            value_443 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_442, "LoggerService", True)
                            value_444 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_443, "prototype", True)
                            local_t2p_l26_3953cfda15_444 = value_444
                            value_446 = local_t2p_l25_e68f9c066f_440
                            value_447 = value_446
                            value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_447,))
                            local_t2p_l27_bbe1d21ecf_448 = value_448
                            value_450 = local_t2p_l17_abcbcd630c_364
                            value_451 = _Cell(value_450)
                            value_452 = local_t2p_l25_e68f9c066f_440
                            value_453 = _Cell(value_452)
                            def value_454(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_455 = capture0._value if not capture0._state else capture0.get()
                                    value_456 = _Cell(value_455)
                                    value_457 = capture1._value if not capture1._state else capture1.get()
                                    value_458 = _Cell(value_457)
                                    return value_454(value_456, value_458)
                                return _Function(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc, invoke, clone, state._function_code(unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_call_850_2a64cc1afc), (state, capture0, capture1,))
                            value_459 = value_454(value_451, value_453)
                            value_460 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", True, True, value_459, True)
                            local_t2p_l28_fa5f01525c_460 = value_460
                            value_462 = local_t2p_l26_3953cfda15_444
                            value_463 = local_t2p_l27_bbe1d21ecf_448
                            value_464 = local_t2p_l28_fa5f01525c_460
                            value_465 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_462, value_463, value_464, True, True)
                            value_466 = local_t2p_l28_fa5f01525c_460
                            value_467 = value_466
                            value_468 = value_467
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_469 = local_t2p_l23_70c7383ef8_426
                            value_470 = local_t2p_l24_80c640f929_429
                            value_471 = value_470 + 1.0
                            value_472 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_469, value_471, True)
                            local_t2p_l24_80c640f929_429 = value_472
                        except _Continue:
                            continue
                        except _Break:
                            break
                value_433()
            except _Thrown as value_432:
                if value_432.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l29_4c5d1997b2_472 = _Cell(value_432.value)
                    value_474 = None
                    try:
                        try:
                            def value_476():
                                nonlocal local_t2p_l24_80c640f929_429
                                value_477 = local_t2p_l23_70c7383ef8_426
                                value_478 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_477, True)
                            value_476()
                        except _Thrown as value_475:
                            if value_475.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l30_f4b3324412_478 = _Cell(value_475.value)
                            else:
                                raise
                    except BaseException as value_475:
                        value_474 = value_475
                    if not isinstance(value_474, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_474):
                                pass
                        except BaseException as value_475:
                            value_474 = value_475
                    if value_474 is not None:
                        raise value_474
                    value_480 = local_t2p_l29_4c5d1997b2_472._value if not local_t2p_l29_4c5d1997b2_472._state else local_t2p_l29_4c5d1997b2_472.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_480, True)
                else:
                    raise
        except BaseException as value_432:
            value_431 = value_432
        if not isinstance(value_431, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_431):
                    def value_481():
                        nonlocal local_t2p_l24_80c640f929_429
                        value_482 = local_t2p_l23_70c7383ef8_426
                        value_483 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_482, True)
                    value_481()
            except BaseException as value_432:
                value_431 = value_432
        if value_431 is not None:
            raise value_431
        value_484 = local_t2p_l19_4c1a73dcb3_375
        value_485 = value_484
        value_486 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_363, value_485, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d = False
def fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d"
    if not _by_value:
        local_t2p_l263_8a9df07565_0 = local_t2p_l263_8a9df07565_0._value if not local_t2p_l263_8a9df07565_0._state else local_t2p_l263_8a9df07565_0.get()
        local_t2p_l264_f5e4a8caf5_1 = local_t2p_l264_f5e4a8caf5_1._value if not local_t2p_l264_f5e4a8caf5_1._state else local_t2p_l264_f5e4a8caf5_1.get()
        local_t2p_l265_b22032509d_2 = local_t2p_l265_b22032509d_2._value if not local_t2p_l265_b22032509d_2._state else local_t2p_l265_b22032509d_2.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d, unit_51fda80c043a, unit_5277b7643e3c
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_e as unit_5277b7643e3c
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_310_b95ff9303d = True
    try:
        value_4 = local_t2p_l263_8a9df07565_0
        value_5 = local_t2p_l264_f5e4a8caf5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l265_b22032509d_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l265_b22032509d_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_5277b7643e3c.fn_vendor_cordis_src_logger_ts_t2p_method_3_8d11a4b2ae(state, value_4, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1 = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l291_5809a249c8_3, local_t2p_l292_88a9b18506_4, local_t2p_l293_f687b2b006_5, local_t2p_l294_45012bf809_6, local_t2p_l295_2000fa4f39_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1"
    if not _by_value:
        local_t2p_l288_8122bdc4d3_0 = local_t2p_l288_8122bdc4d3_0._value if not local_t2p_l288_8122bdc4d3_0._state else local_t2p_l288_8122bdc4d3_0.get()
        local_t2p_l289_4cb4af9464_1 = local_t2p_l289_4cb4af9464_1._value if not local_t2p_l289_4cb4af9464_1._state else local_t2p_l289_4cb4af9464_1.get()
        local_t2p_l290_3751000242_2 = local_t2p_l290_3751000242_2._value if not local_t2p_l290_3751000242_2._state else local_t2p_l290_3751000242_2.get()
        local_t2p_l291_5809a249c8_3 = local_t2p_l291_5809a249c8_3._value if not local_t2p_l291_5809a249c8_3._state else local_t2p_l291_5809a249c8_3.get()
        local_t2p_l295_2000fa4f39_7 = local_t2p_l295_2000fa4f39_7._value if not local_t2p_l295_2000fa4f39_7._state else local_t2p_l295_2000fa4f39_7.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8072cb8ae5db, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c54183645c97, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_7 as unit_8072cb8ae5db
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_3 as unit_c54183645c97
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_4606__c495ffe1c1 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sn", False, True)
        local_t2p_l296_e9b6d1fa5b_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ts", False, True)
        local_t2p_l297_2848b409cc_11 = value_11
        value_13 = local_t2p_l295_2000fa4f39_7
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "length", True)
        value_15 = 1.0
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_14, value_16, True)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        local_t2p_l298_485020c907_19 = value_19
        value_21 = local_t2p_l298_485020c907_19
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_24 = local_t2p_l295_2000fa4f39_7
            value_25 = 0.0
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
            value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_24, value_26, True)
            value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_27, value_28, True)
            value_30 = value_29
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
            value_23 = value_31
        else:
            value_32 = local_t2p_l298_485020c907_19
            value_23 = value_32
        value_33 = value_23
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_35 = local_t2p_l295_2000fa4f39_7
            value_36 = 0.0
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
            value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_35, value_37, True)
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "cause", True)
            value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
            if value_40:
                value_41 = local_t2p_l289_4cb4af9464_1
                local_t2p_l299_75376850f1_41 = value_41
                value_43 = local_t2p_l299_75376850f1_41
                value_44 = local_t2p_l290_3751000242_2
                value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_44, True)
                local_t2p_l300_5837fcac6d_45 = value_45
                value_47 = local_t2p_l299_75376850f1_41
                value_48 = local_t2p_l300_5837fcac6d_45
                value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
                local_t2p_l301_ffbfeb1fe0_49 = value_49
                value_51 = local_t2p_l301_ffbfeb1fe0_49
                value_52 = local_t2p_l299_75376850f1_41
                value_53 = local_t2p_l300_5837fcac6d_45
                value_54 = local_t2p_l295_2000fa4f39_7
                value_55 = 0.0
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
                value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_54, value_56, True)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "cause", True)
                value_59 = _Cell(value_58)
                value_60 = _Vector([value_59], 1)
                local_t2p_l302_10e8864d93_60 = _Cell(value_60)
                value_62 = local_t2p_l302_10e8864d93_60
                value_63 = value_62
                value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_63, True)
                value_65 = value_64
            else:
                def value_66():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_66()
                    return _Function(unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d, invoke, clone, state._function_code(unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_call_ven_2ffd7c468d), (state, ))
                value_67 = value_66()
                value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_logger_ts:2335", "isAggregateError", 1.0, "", True, True, value_67, True)
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_70():
                    nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l291_5809a249c8_3, local_t2p_l295_2000fa4f39_7
                    value_71 = local_t2p_l295_2000fa4f39_7
                    value_72 = 0.0
                    value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_72,))
                    value_74 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_71, value_73, True)
                    value_75 = _Cell(value_74)
                    value_76 = _Vector([value_75], 1)
                    local_t2p_l303_3e82642130_76 = _Cell(value_76)
                    value_78 = local_t2p_l303_3e82642130_76
                    value_79 = value_78
                    return value_79
                value_80 = value_70()
                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_68, value_69, value_80, "isAggregateError", True, True)
                local_t2p_l304_f7bf752b09_81 = value_81
                value_83 = local_t2p_l304_f7bf752b09_81
                value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_83, True)
                if value_84:
                    value_86 = local_t2p_l295_2000fa4f39_7
                    value_87 = 0.0
                    value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
                    value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_86, value_88, True)
                    value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "errors", True)
                    value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "length", True)
                    value_85 = value_91
                else:
                    value_92 = local_t2p_l304_f7bf752b09_81
                    value_85 = value_92
                value_93 = value_85
                value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_93, True)
                if value_94:
                    def value_95():
                        nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l291_5809a249c8_3, local_t2p_l295_2000fa4f39_7
                        value_96 = local_t2p_l295_2000fa4f39_7
                        value_97 = 0.0
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_97,))
                        value_99 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_96, value_98, True)
                        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "errors", True)
                        local_t2p_l305_b60955803d_100 = value_100
                        value_102 = local_t2p_l305_b60955803d_100
                        value_103 = "forEach"
                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                        value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_102, value_104, True)
                        local_t2p_l306_e215249c92_105 = value_105
                        value_107 = local_t2p_l305_b60955803d_100
                        value_108 = local_t2p_l306_e215249c92_105
                        value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_107, value_108, True)
                        local_t2p_l307_165bfd6498_109 = value_109
                        value_111 = local_t2p_l307_165bfd6498_109
                        value_112 = local_t2p_l305_b60955803d_100
                        value_113 = local_t2p_l306_e215249c92_105
                        value_114 = local_t2p_l288_8122bdc4d3_0
                        value_115 = _Cell(value_114)
                        value_116 = local_t2p_l289_4cb4af9464_1
                        value_117 = _Cell(value_116)
                        value_118 = local_t2p_l290_3751000242_2
                        value_119 = _Cell(value_118)
                        def value_120(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5, argument6):
                                return unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_121 = capture0._value if not capture0._state else capture0.get()
                                value_122 = _Cell(value_121)
                                value_123 = capture1._value if not capture1._state else capture1.get()
                                value_124 = _storage._copy_e18b50ad06c684(value_123, True)
                                value_125 = _Cell(value_124)
                                value_126 = capture2._value if not capture2._state else capture2.get()
                                value_127 = _storage._copy_e18b50ad06c684(value_126, True)
                                value_128 = _Cell(value_127)
                                return value_120(value_122, value_125, value_128)
                            return _Function(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f, invoke, clone, state._function_code(unit_8072cb8ae5db.fn_vendor_cordis_src_logger_ts_t2p_call_498_03c4ea1d6f), (state, capture0, capture1, capture2,))
                        value_129 = value_120(value_115, value_117, value_119)
                        value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_129, True)
                        value_131 = _Cell(value_130)
                        value_132 = _Vector([value_131], 1)
                        local_t2p_l308_3e54626ab3_132 = _Cell(value_132)
                        value_134 = local_t2p_l308_3e54626ab3_132
                        value_135 = value_134
                        value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_111, value_112, value_113, value_135, True)
                        value_137 = value_136
                        return value_137
                    value_138 = value_95()
                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    raise _Return(value_139)
                else:
                    pass
        else:
            pass
        value_140 = local_t2p_l296_e9b6d1fa5b_9
        value_141 = local_t2p_l289_4cb4af9464_1
        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_141, "service", True)
        local_t2p_l309_1a90556cb8_142 = value_142
        value_144 = "_snMessage"
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        local_t2p_l310_3975a271aa_145 = value_145
        value_147 = local_t2p_l309_1a90556cb8_142
        value_148 = local_t2p_l310_3975a271aa_145
        value_149 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_147, value_148, True)
        value_150 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_149, True)
        local_t2p_l311_53ad2dc0e0_150 = value_150
        value_152 = local_t2p_l311_53ad2dc0e0_150
        value_153 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_152, 1.0, True)
        local_t2p_l312_ab6f8b126c_153 = value_153
        value_155 = local_t2p_l309_1a90556cb8_142
        value_156 = local_t2p_l310_3975a271aa_145
        value_157 = local_t2p_l312_ab6f8b126c_153
        value_158 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_155, value_156, value_157, True, True)
        value_159 = local_t2p_l312_ab6f8b126c_153
        value_160 = value_159
        value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_140, value_160, True)
        value_162 = local_t2p_l297_2848b409cc_11
        value_163 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Date", True, True)
        local_t2p_l313_f74b5ddcdd_163 = value_163
        value_165 = local_t2p_l313_f74b5ddcdd_163
        value_166 = "now"
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
        value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_165, value_167, True)
        local_t2p_l314_1c638b37ab_168 = value_168
        value_170 = local_t2p_l313_f74b5ddcdd_163
        value_171 = local_t2p_l314_1c638b37ab_168
        value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_170, value_171, True)
        local_t2p_l315_124c45f2b1_172 = value_172
        value_174 = local_t2p_l315_124c45f2b1_172
        value_175 = local_t2p_l313_f74b5ddcdd_163
        value_176 = local_t2p_l314_1c638b37ab_168
        value_177 = _Vector([], 0)
        local_t2p_l316_152145f1e3_177 = _Cell(value_177)
        value_179 = local_t2p_l316_152145f1e3_177
        value_180 = value_179
        value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_174, value_175, value_176, value_180, True)
        value_182 = value_181
        value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_162, value_182, True)
        value_184 = local_t2p_l289_4cb4af9464_1
        value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_184, "service", True)
        value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_185, "exporters", True)
        local_t2p_l317_421895d534_186 = value_186
        value_188 = local_t2p_l317_421895d534_186
        value_189 = "values"
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
        value_191 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_188, value_190, True)
        local_t2p_l318_9016ab678c_191 = value_191
        value_193 = local_t2p_l317_421895d534_186
        value_194 = local_t2p_l318_9016ab678c_191
        value_195 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_193, value_194, True)
        local_t2p_l319_55f9447d0a_195 = value_195
        value_197 = local_t2p_l319_55f9447d0a_195
        value_198 = local_t2p_l317_421895d534_186
        value_199 = local_t2p_l318_9016ab678c_191
        value_200 = _Vector([], 0)
        local_t2p_l320_011cf9de93_200 = _Cell(value_200)
        value_202 = local_t2p_l320_011cf9de93_200
        value_203 = value_202
        value_204 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_197, value_198, value_199, value_203, True)
        value_205 = value_204
        value_206 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_205, True)
        local_t2p_l321_fbd27d887b_206 = value_206
        value_208 = local_t2p_l321_fbd27d887b_206
        value_209 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_208, 0.0, True)
        local_t2p_l322_de35ee4485_209 = value_209
        value_211 = None
        try:
            try:
                while True:
                    value_213 = local_t2p_l322_de35ee4485_209
                    value_214 = value_213 >= 0.0
                    value_215 = value_214
                    if not value_215:
                        break
                    try:
                        def value_216():
                            nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l291_5809a249c8_3, local_t2p_l295_2000fa4f39_7, local_t2p_l322_de35ee4485_209
                            value_217 = local_t2p_l321_fbd27d887b_206
                            value_218 = local_t2p_l322_de35ee4485_209
                            value_219 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_217, value_218, True)
                            local_t2p_l323_ed570822ba_219 = value_219
                            value_221 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "targetLevel", False, True)
                            local_t2p_l324_b4cf9a5979_221 = value_221
                            value_223 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "message", False, True)
                            local_t2p_l325_70cef00322_223 = value_223
                            value_225 = local_t2p_l324_b4cf9a5979_221
                            value_226 = local_t2p_l323_ed570822ba_219
                            value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_226, "levels", True)
                            local_t2p_l326_c078a6d1d4_227 = value_227
                            value_229 = local_t2p_l326_c078a6d1d4_227
                            value_230 = value_229.tag
                            value_231 = value_230 == 0
                            value_232 = value_231
                            if not value_231:
                                value_233 = local_t2p_l326_c078a6d1d4_227
                                value_234 = value_233.tag
                                value_235 = value_234 == 1
                                value_232 = value_235
                            if value_232:
                                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_236 = value_237
                            else:
                                value_238 = local_t2p_l326_c078a6d1d4_227
                                value_239 = local_t2p_l289_4cb4af9464_1
                                value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_239, "name", True)
                                value_241 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_238, value_240, True)
                                value_236 = value_241
                            value_242 = value_236
                            local_t2p_l327_e6eb69a503_242 = _Cell(value_242)
                            while True:
                                value_244 = True
                                if not value_244:
                                    break
                                try:
                                    value_245 = local_t2p_l327_e6eb69a503_242._value if not local_t2p_l327_e6eb69a503_242._state else local_t2p_l327_e6eb69a503_242.get()
                                    value_246 = value_245.tag
                                    value_247 = value_246 == 0
                                    value_248 = value_247
                                    if not value_247:
                                        value_249 = local_t2p_l327_e6eb69a503_242._value if not local_t2p_l327_e6eb69a503_242._state else local_t2p_l327_e6eb69a503_242.get()
                                        value_250 = value_249.tag
                                        value_251 = value_250 == 1
                                        value_248 = value_251
                                    if value_248:
                                        value_252 = local_t2p_l323_ed570822ba_219
                                        value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_252, "levels", True)
                                        local_t2p_l328_670452ffce_253 = value_253
                                        value_255 = local_t2p_l328_670452ffce_253
                                        value_256 = value_255.tag
                                        value_257 = value_256 == 0
                                        value_258 = value_257
                                        if not value_257:
                                            value_259 = local_t2p_l328_670452ffce_253
                                            value_260 = value_259.tag
                                            value_261 = value_260 == 1
                                            value_258 = value_261
                                        if value_258:
                                            value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            value_262 = value_263
                                        else:
                                            value_264 = local_t2p_l328_670452ffce_253
                                            value_265 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_264, "default", True)
                                            value_262 = value_265
                                        value_266 = value_262
                                        local_t2p_l327_e6eb69a503_242._value = value_266
                                        local_t2p_l327_e6eb69a503_242._state = 0
                                    else:
                                        raise _Break()
                                    value_267 = local_t2p_l327_e6eb69a503_242._value if not local_t2p_l327_e6eb69a503_242._state else local_t2p_l327_e6eb69a503_242.get()
                                    value_268 = value_267.tag
                                    value_269 = value_268 == 0
                                    value_270 = value_269
                                    if not value_269:
                                        value_271 = local_t2p_l327_e6eb69a503_242._value if not local_t2p_l327_e6eb69a503_242._state else local_t2p_l327_e6eb69a503_242.get()
                                        value_272 = value_271.tag
                                        value_273 = value_272 == 1
                                        value_270 = value_273
                                    if value_270:
                                        value_274 = local_t2p_l289_4cb4af9464_1
                                        value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_274, "level", True)
                                        local_t2p_l327_e6eb69a503_242._value = value_275
                                        local_t2p_l327_e6eb69a503_242._state = 0
                                    else:
                                        raise _Break()
                                    value_276 = local_t2p_l327_e6eb69a503_242._value if not local_t2p_l327_e6eb69a503_242._state else local_t2p_l327_e6eb69a503_242.get()
                                    value_277 = value_276.tag
                                    value_278 = value_277 == 0
                                    value_279 = value_278
                                    if not value_278:
                                        value_280 = local_t2p_l327_e6eb69a503_242._value if not local_t2p_l327_e6eb69a503_242._state else local_t2p_l327_e6eb69a503_242.get()
                                        value_281 = value_280.tag
                                        value_282 = value_281 == 1
                                        value_279 = value_282
                                    if value_279:
                                        value_283 = 2.0
                                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_283,))
                                        local_t2p_l327_e6eb69a503_242._value = value_284
                                        local_t2p_l327_e6eb69a503_242._state = 0
                                    else:
                                        raise _Break()
                                    raise _Break()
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
                            value_285 = local_t2p_l327_e6eb69a503_242._value if not local_t2p_l327_e6eb69a503_242._state else local_t2p_l327_e6eb69a503_242.get()
                            value_286 = value_285
                            value_287 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_225, value_286, True)
                            value_288 = local_t2p_l324_b4cf9a5979_221
                            value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288, True)
                            value_290 = local_t2p_l291_5809a249c8_3
                            value_291 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_289, value_290, "Lt", True)
                            value_292 = value_291
                            value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_292,))
                            value_294 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_293, True)
                            if value_294:
                                raise _Continue()
                            else:
                                pass
                            value_295 = local_t2p_l325_70cef00322_223
                            value_296 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            local_t2p_l329_66e44cccec_296 = value_296
                            value_298 = local_t2p_l329_66e44cccec_296
                            value_299 = local_t2p_l296_e9b6d1fa5b_9
                            value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_299, True)
                            value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_298, "sn", value_300, True)
                            value_302 = local_t2p_l329_66e44cccec_296
                            value_303 = local_t2p_l297_2848b409cc_11
                            value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303, True)
                            value_305 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_302, "ts", value_304, True)
                            value_306 = local_t2p_l329_66e44cccec_296
                            value_307 = local_t2p_l290_3751000242_2
                            value_308 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_306, "type", value_307, True)
                            value_309 = local_t2p_l329_66e44cccec_296
                            value_310 = local_t2p_l291_5809a249c8_3
                            value_311 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_309, "level", value_310, True)
                            value_312 = local_t2p_l329_66e44cccec_296
                            value_313 = local_t2p_l289_4cb4af9464_1
                            value_314 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_313, "name", True)
                            value_315 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_312, "name", value_314, True)
                            value_316 = local_t2p_l329_66e44cccec_296
                            value_317 = local_t2p_l289_4cb4af9464_1
                            value_318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_317, "meta", True)
                            value_319 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_316, value_318, True)
                            value_320 = local_t2p_l329_66e44cccec_296
                            value_321 = local_t2p_l295_2000fa4f39_7
                            value_322 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_320, "args", value_321, True)
                            value_323 = local_t2p_l329_66e44cccec_296
                            value_324 = value_323
                            value_325 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_295, value_324, True)
                            value_326 = local_t2p_l323_ed570822ba_219
                            local_t2p_l330_a7a556d2e6_326 = value_326
                            value_328 = local_t2p_l330_a7a556d2e6_326
                            value_329 = "export"
                            value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_329,))
                            value_331 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_328, value_330, True)
                            local_t2p_l331_04a0b96ad3_331 = value_331
                            value_333 = local_t2p_l330_a7a556d2e6_326
                            value_334 = local_t2p_l331_04a0b96ad3_331
                            value_335 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_333, value_334, True)
                            local_t2p_l332_2e8e5cea2c_335 = value_335
                            value_337 = local_t2p_l332_2e8e5cea2c_335
                            value_338 = local_t2p_l330_a7a556d2e6_326
                            value_339 = local_t2p_l331_04a0b96ad3_331
                            value_340 = local_t2p_l325_70cef00322_223
                            value_341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_340, True)
                            value_342 = _Cell(value_341)
                            value_343 = _Vector([value_342], 1)
                            local_t2p_l333_c4a0bbdee7_343 = _Cell(value_343)
                            value_345 = local_t2p_l333_c4a0bbdee7_343
                            value_346 = value_345
                            value_347 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_337, value_338, value_339, value_346, True)
                            value_348 = value_347
                        value_216()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_349():
                            nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l291_5809a249c8_3, local_t2p_l295_2000fa4f39_7, local_t2p_l322_de35ee4485_209
                            value_350 = local_t2p_l321_fbd27d887b_206
                            value_351 = local_t2p_l322_de35ee4485_209
                            value_352 = value_351 + 1.0
                            value_353 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_350, value_352, True)
                            local_t2p_l322_de35ee4485_209 = value_353
                        value_349()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_212:
                if value_212.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l334_b526001ead_353 = _Cell(value_212.value)
                    value_355 = None
                    try:
                        try:
                            def value_357():
                                nonlocal local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l291_5809a249c8_3, local_t2p_l295_2000fa4f39_7, local_t2p_l322_de35ee4485_209
                                value_358 = local_t2p_l321_fbd27d887b_206
                                value_359 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_358, True)
                            value_357()
                        except _Thrown as value_356:
                            if value_356.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l335_a902c26e78_359 = _Cell(value_356.value)
                            else:
                                raise
                    except BaseException as value_356:
                        value_355 = value_356
                    if not isinstance(value_355, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_355):
                                pass
                        except BaseException as value_356:
                            value_355 = value_356
                    if value_355 is not None:
                        raise value_355
                    value_361 = local_t2p_l334_b526001ead_353._value if not local_t2p_l334_b526001ead_353._state else local_t2p_l334_b526001ead_353.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_361, True)
                else:
                    raise
        except BaseException as value_212:
            value_211 = value_212
        if not isinstance(value_211, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_211):
                    value_362 = local_t2p_l321_fbd27d887b_206
                    value_363 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_362, True)
            except BaseException as value_212:
                value_211 = value_212
        if value_211 is not None:
            raise value_211
        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_364)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea = False
def fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea(state, local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1, local_t2p_l503_ed16e6bea3_2, local_t2p_l504_6040cb87d3_3, local_t2p_l505_c54c4e8bce_4, local_t2p_l506_edb8dfdf9f_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea"
    if not _by_value:
        local_t2p_l501_1fb8749e80_0 = local_t2p_l501_1fb8749e80_0._value if not local_t2p_l501_1fb8749e80_0._state else local_t2p_l501_1fb8749e80_0.get()
        local_t2p_l502_99e128b1e4_1 = local_t2p_l502_99e128b1e4_1._value if not local_t2p_l502_99e128b1e4_1._state else local_t2p_l502_99e128b1e4_1.get()
        local_t2p_l503_ed16e6bea3_2 = local_t2p_l503_ed16e6bea3_2._value if not local_t2p_l503_ed16e6bea3_2._state else local_t2p_l503_ed16e6bea3_2.get()
        local_t2p_l504_6040cb87d3_3 = local_t2p_l504_6040cb87d3_3._value if not local_t2p_l504_6040cb87d3_3._state else local_t2p_l504_6040cb87d3_3.get()
        local_t2p_l506_edb8dfdf9f_5 = local_t2p_l506_edb8dfdf9f_5._value if not local_t2p_l506_edb8dfdf9f_5._state else local_t2p_l506_edb8dfdf9f_5.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea, unit_51fda80c043a, unit_c54183645c97
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_3 as unit_c54183645c97
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_717_6fdfe963ea = True
    try:
        value_7 = local_t2p_l501_1fb8749e80_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l502_99e128b1e4_1
        value_10 = local_t2p_l506_edb8dfdf9f_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l503_ed16e6bea3_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l504_6040cb87d3_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l506_edb8dfdf9f_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_fn_7171__e49020f99b(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value
