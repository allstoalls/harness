# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ea6f87c0b = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ea6f87c0b(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ea6f87c0b"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
        local_t2p_l6_67104717c4_5 = local_t2p_l6_67104717c4_5._value if not local_t2p_l6_67104717c4_5._state else local_t2p_l6_67104717c4_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ea6f87c0b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ea6f87c0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ea6f87c0b = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l7_cf2c831fd4_7 = value_7
        value_9 = local_t2p_l7_cf2c831fd4_7
        value_10 = "defineProperty"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l8_73d7c64049_12 = value_12
        value_14 = local_t2p_l7_cf2c831fd4_7
        value_15 = local_t2p_l8_73d7c64049_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l9_48b1474cb7_16 = value_16
        value_18 = local_t2p_l9_48b1474cb7_16
        value_19 = local_t2p_l7_cf2c831fd4_7
        value_20 = local_t2p_l8_73d7c64049_12
        value_21 = local_t2p_l4_683efe3e44_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l5_b0cb50bf84_4
        value_24 = _Cell(value_23)
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l10_bfb1783f2d_25 = value_25
        value_27 = local_t2p_l10_bfb1783f2d_25
        value_28 = True
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "configurable", value_29, True)
        value_31 = local_t2p_l10_bfb1783f2d_25
        value_32 = False
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_31, "enumerable", value_33, True)
        value_35 = local_t2p_l10_bfb1783f2d_25
        value_36 = local_t2p_l5_b0cb50bf84_4
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l6_67104717c4_5
        value_39 = _Cell(value_38)
        def value_40(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn____npm_cache_packages_e149b34141797f1bdf_9a5e9f06ed(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _storage._copy_e18b50ad06c684(value_41, True)
                value_43 = _Cell(value_42)
                value_44 = capture1._value if not capture1._state else capture1.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                return value_40(value_43, value_46)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9a5e9f06ed, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9a5e9f06ed), (state, capture0, capture1,))
        value_47 = value_40(value_37, value_39)
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "get() {\n            const value = make(this);\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n            return value;\n        }", False, True, value_47, True)
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_35, "get", value_48, True)
        value_50 = local_t2p_l10_bfb1783f2d_25
        value_51 = local_t2p_l5_b0cb50bf84_4
        value_52 = _Cell(value_51)
        def value_53(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_a02d1fb610(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_54 = capture0._value if not capture0._state else capture0.get()
                value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                value_56 = _Cell(value_55)
                return value_53(value_56)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a02d1fb610, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a02d1fb610), (state, capture0,))
        value_57 = value_53(value_52)
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 1.0, "set(value) {\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n        }", False, True, value_57, True)
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, "set", value_58, True)
        value_60 = local_t2p_l10_bfb1783f2d_25
        value_61 = value_60
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_22, value_24, value_62], 3)
        local_t2p_l11_3de17e38ad_63 = _Cell(value_63)
        value_65 = local_t2p_l11_3de17e38ad_63
        value_66 = value_65
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_66, True)
        value_68 = value_67
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_69
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_727066e6ce = False
def fn____npm_cache_packages_e149b34141797f1bdf_727066e6ce(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_727066e6ce"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_727066e6ce, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_727066e6ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_727066e6ce = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e04faae3e4
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakSet", True, True)
        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "prototype", True)
        value_5 = _Cell(value_4)
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "prototype", True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_5, value_8], 2)
        local_t2p_l12_ce5cecb714_9 = _Cell(value_9)
        value_11 = local_t2p_l12_ce5cecb714_9
        value_12 = value_11
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l13_7c5e0b83ce_15 = _Cell(value_15)
        value_17 = local_t2p_l13_7c5e0b83ce_15
        value_18 = value_17
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_2, value_18, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_19, True)
        value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_4a32d1f4c4
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_5a9183970b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_22()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5a9183970b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5a9183970b), (state, ))
        value_23 = value_22()
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "initializer", 2.0, "(inst, issues) => {\n    $ZodError.init(inst, issues);\n    inst.name = \"ZodError\";\n    const proto = Object.getPrototypeOf(inst);\n    if (_installedErrorProtos.has(proto))\n        return;\n    _installedErrorProtos.add(proto);\n    _lazyMethod(proto, \"format\", (self) => (mapper) => core.formatError(self, mapper));\n    _lazyMethod(proto, \"flatten\", (self) => (mapper) => core.flattenError(self, mapper));\n    _lazyMethod(proto, \"addIssue\", (self) => (issue) => {\n        self.issues.push(issue);\n        self.message = JSON.stringify(self.issues, util.jsonStringifyReplacer, 2);\n    });\n    _lazyMethod(proto, \"addIssues\", (self) => (issues) => {\n        self.issues.push(...issues);\n        self.message = JSON.stringify(self.issues, util.jsonStringifyReplacer, 2);\n    });\n    Object.defineProperty(proto, \"isEmpty\", {\n        configurable: true,\n        enumerable: false,\n        get() {\n            return this.issues.length === 0;\n        },\n    });\n}", False, True, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_24, True)
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_8f682f885e
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_27, True)
        local_t2p_l14_1e0578a88a_28 = value_28
        value_30 = local_t2p_l14_1e0578a88a_28
        value_31 = "$constructor"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l15_c11a0aeb31_33 = value_33
        value_35 = local_t2p_l14_1e0578a88a_28
        value_36 = local_t2p_l15_c11a0aeb31_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l16_0ee134e0ea_37 = value_37
        value_39 = local_t2p_l16_0ee134e0ea_37
        value_40 = local_t2p_l14_1e0578a88a_28
        value_41 = local_t2p_l15_c11a0aeb31_33
        value_42 = "ZodError"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = _Cell(value_43)
        value_45 = state.global____npm_cache_packages_e149b34141797f1bdf_4a32d1f4c4
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, "initializer", True)
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_44, value_47], 2)
        local_t2p_l17_abcbcd630c_48 = _Cell(value_48)
        value_50 = local_t2p_l17_abcbcd630c_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_51, True)
        value_53 = value_52
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_53, True)
        value_55 = state.global____npm_cache_packages_e149b34141797f1bdf_d185139dfa
        value_55 = value_55._value if not value_55._state else value_55.get()
        value_56 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_56 = value_56._value if not value_56._state else value_56.get()
        value_57 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_56, True)
        local_t2p_l18_8601e4b9fd_57 = value_57
        value_59 = local_t2p_l18_8601e4b9fd_57
        value_60 = "$constructor"
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
        value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_59, value_61, True)
        local_t2p_l19_4c1a73dcb3_62 = value_62
        value_64 = local_t2p_l18_8601e4b9fd_57
        value_65 = local_t2p_l19_4c1a73dcb3_62
        value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_65, True)
        local_t2p_l20_414de710bd_66 = value_66
        value_68 = local_t2p_l20_414de710bd_66
        value_69 = local_t2p_l18_8601e4b9fd_57
        value_70 = local_t2p_l19_4c1a73dcb3_62
        value_71 = "ZodError"
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
        value_73 = _Cell(value_72)
        value_74 = state.global____npm_cache_packages_e149b34141797f1bdf_4a32d1f4c4
        value_74 = value_74._value if not value_74._state else value_74.get()
        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_74, "initializer", True)
        value_76 = _Cell(value_75)
        value_77 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_78 = _Cell(value_77)
        value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l21_5df930dc86_79 = value_79
        value_81 = local_t2p_l21_5df930dc86_79
        value_82 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_81, "Parent", value_82, True)
        value_84 = local_t2p_l21_5df930dc86_79
        value_85 = value_84
        value_86 = _Cell(value_85)
        value_87 = _Vector([value_73, value_76, value_78, value_86], 4)
        local_t2p_l22_ac72df1520_87 = _Cell(value_87)
        value_89 = local_t2p_l22_ac72df1520_87
        value_90 = value_89
        value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_68, value_69, value_70, value_90, True)
        value_92 = value_91
        value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_92, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c6df14c153 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c6df14c153(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c6df14c153"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c6df14c153, unit_27fa1200fdb8, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c6df14c153:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c6df14c153 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_2, value_4, value_6], 3)
        local_t2p_l23_70c7383ef8_7 = _Cell(value_7)
        value_9 = local_t2p_l23_70c7383ef8_7
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7354571177 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7354571177(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7354571177"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7354571177, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7354571177:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7354571177 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_268259a9b3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_268259a9b3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_268259a9b3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_268259a9b3, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_268259a9b3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_268259a9b3 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_a93ed4feed(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a93ed4feed, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a93ed4feed), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "ZodError", value_1, "ZodError_2231", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_dc4177c824(state)
            def clone():
                return value_7()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_dc4177c824, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_dc4177c824), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "ZodRealError", value_6, "ZodRealError_2313", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l24_80c640f929_11 = _Cell(value_11)
        value_13 = local_t2p_l24_80c640f929_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e94e9e2057 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e94e9e2057(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e94e9e2057"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e94e9e2057, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e94e9e2057:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e94e9e2057 = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_637f7a864f(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_637f7a864f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_637f7a864f), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "$ZodError", "../core/index.js", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l25_e68f9c066f_5 = _Cell(value_5)
        value_7 = local_t2p_l25_e68f9c066f_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_637f7a864f = False
def fn____npm_cache_packages_e149b34141797f1bdf_637f7a864f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_637f7a864f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_637f7a864f, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_637f7a864f:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_637f7a864f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ec99dd015 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ec99dd015(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ec99dd015"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ec99dd015, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ec99dd015:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ec99dd015 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c60d1eda2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c60d1eda2(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, local_t2p_l28_fa5f01525c_2, local_t2p_l29_4c5d1997b2_3, local_t2p_l30_f4b3324412_4, local_t2p_l31_c45a39a612_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c60d1eda2"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
        local_t2p_l31_c45a39a612_5 = local_t2p_l31_c45a39a612_5._value if not local_t2p_l31_c45a39a612_5._state else local_t2p_l31_c45a39a612_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c60d1eda2, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c60d1eda2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c60d1eda2 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l32_adacdc6612_7 = value_7
        value_9 = local_t2p_l32_adacdc6612_7
        value_10 = local_t2p_l27_bbe1d21ecf_1
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = local_t2p_l31_c45a39a612_5
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l33_2273933e52_14 = _Cell(value_14)
        value_16 = local_t2p_l33_2273933e52_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_17, "make", True, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_18, True)
        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l34_ff37ecc8ca_20 = value_20
        value_22 = local_t2p_l34_ff37ecc8ca_20
        value_23 = "defineProperty"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l35_b2aa569bbd_25 = value_25
        value_27 = local_t2p_l34_ff37ecc8ca_20
        value_28 = local_t2p_l35_b2aa569bbd_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l36_817f2a98e4_29 = value_29
        value_31 = local_t2p_l36_817f2a98e4_29
        value_32 = local_t2p_l34_ff37ecc8ca_20
        value_33 = local_t2p_l35_b2aa569bbd_25
        value_34 = local_t2p_l31_c45a39a612_5
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l26_3953cfda15_0
        value_37 = _Cell(value_36)
        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l37_91a9f6584d_38 = value_38
        value_40 = local_t2p_l37_91a9f6584d_38
        value_41 = local_t2p_l32_adacdc6612_7
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "value", value_42, True)
        value_44 = local_t2p_l37_91a9f6584d_38
        value_45 = True
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "configurable", value_46, True)
        value_48 = local_t2p_l37_91a9f6584d_38
        value_49 = True
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_48, "writable", value_50, True)
        value_52 = local_t2p_l37_91a9f6584d_38
        value_53 = value_52
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_35, value_37, value_54], 3)
        local_t2p_l38_1ba6fabe56_55 = _Cell(value_55)
        value_57 = local_t2p_l38_1ba6fabe56_55
        value_58 = value_57
        value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_58, True)
        value_60 = value_59
        value_61 = local_t2p_l32_adacdc6612_7
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
        return value_62
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_63
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_9a5e9f06ed(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4, local_t2p_l44_98e87f3811_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a5e9f06ed"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
        local_t2p_l42_cf6373f4d7_3 = local_t2p_l42_cf6373f4d7_3._value if not local_t2p_l42_cf6373f4d7_3._state else local_t2p_l42_cf6373f4d7_3.get()
        local_t2p_l43_afdf41e8b9_4 = local_t2p_l43_afdf41e8b9_4._value if not local_t2p_l43_afdf41e8b9_4._state else local_t2p_l43_afdf41e8b9_4.get()
        local_t2p_l44_98e87f3811_5 = local_t2p_l44_98e87f3811_5._value if not local_t2p_l44_98e87f3811_5._state else local_t2p_l44_98e87f3811_5.get()
    try:
        value_7 = local_t2p_l39_f5e4bdac94_0
        value_8 = local_t2p_l40_8779ef86a9_1
        value_9 = local_t2p_l44_98e87f3811_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l41_2e65edf862_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l42_cf6373f4d7_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l43_afdf41e8b9_4
        value_16 = fn____npm_cache_packages_e149b34141797f1bdf_8c60d1eda2(state, value_7, value_8, value_10, value_12, value_14, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7f99e350fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_7f99e350fa(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f99e350fa"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l49_dfa465f779_4 = local_t2p_l49_dfa465f779_4._value if not local_t2p_l49_dfa465f779_4._state else local_t2p_l49_dfa465f779_4.get()
        local_t2p_l50_a93244f920_5 = local_t2p_l50_a93244f920_5._value if not local_t2p_l50_a93244f920_5._state else local_t2p_l50_a93244f920_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f99e350fa, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f99e350fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f99e350fa = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l51_495981ac44_7 = value_7
        value_9 = local_t2p_l51_495981ac44_7
        value_10 = "defineProperty"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l52_4223434bf1_12 = value_12
        value_14 = local_t2p_l51_495981ac44_7
        value_15 = local_t2p_l52_4223434bf1_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l53_5fc9cb59f5_16 = value_16
        value_18 = local_t2p_l53_5fc9cb59f5_16
        value_19 = local_t2p_l51_495981ac44_7
        value_20 = local_t2p_l52_4223434bf1_12
        value_21 = local_t2p_l49_dfa465f779_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l45_43479e4ff3_0
        value_24 = _Cell(value_23)
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l54_0591951947_25 = value_25
        value_27 = local_t2p_l54_0591951947_25
        value_28 = local_t2p_l50_a93244f920_5
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "value", value_28, True)
        value_30 = local_t2p_l54_0591951947_25
        value_31 = True
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "configurable", value_32, True)
        value_34 = local_t2p_l54_0591951947_25
        value_35 = True
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "writable", value_36, True)
        value_38 = local_t2p_l54_0591951947_25
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_22, value_24, value_40], 3)
        local_t2p_l55_88de113ff7_41 = _Cell(value_41)
        value_43 = local_t2p_l55_88de113ff7_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_44, True)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a02d1fb610 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a02d1fb610(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a02d1fb610"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
        local_t2p_l58_6c79e4146d_2 = local_t2p_l58_6c79e4146d_2._value if not local_t2p_l58_6c79e4146d_2._state else local_t2p_l58_6c79e4146d_2.get()
        local_t2p_l59_1390630493_3 = local_t2p_l59_1390630493_3._value if not local_t2p_l59_1390630493_3._state else local_t2p_l59_1390630493_3.get()
        local_t2p_l60_9f8a8b22eb_4 = local_t2p_l60_9f8a8b22eb_4._value if not local_t2p_l60_9f8a8b22eb_4._state else local_t2p_l60_9f8a8b22eb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a02d1fb610, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a02d1fb610:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a02d1fb610 = True
    try:
        value_6 = local_t2p_l56_3eec12e389_0
        value_7 = local_t2p_l60_9f8a8b22eb_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l57_b6d032597d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l58_6c79e4146d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l59_1390630493_3
        value_14 = local_t2p_l60_9f8a8b22eb_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = fn____npm_cache_packages_e149b34141797f1bdf_7f99e350fa(state, value_6, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f = False
def fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
        local_t2p_l64_adcd6ff785_3 = local_t2p_l64_adcd6ff785_3._value if not local_t2p_l64_adcd6ff785_3._state else local_t2p_l64_adcd6ff785_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f = True
    try:
        value_5 = local_t2p_l62_b3013a9588_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l64_adcd6ff785_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l61_2f58a2b6a6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l64_adcd6ff785_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l64_adcd6ff785_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l64_adcd6ff785_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = fn____npm_cache_packages_e149b34141797f1bdf_8ea6f87c0b(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_641da4930f = False
def fn____npm_cache_packages_e149b34141797f1bdf_641da4930f(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_641da4930f"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l69_b7c6e616fa_4 = local_t2p_l69_b7c6e616fa_4._value if not local_t2p_l69_b7c6e616fa_4._state else local_t2p_l69_b7c6e616fa_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_641da4930f, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_641da4930f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_641da4930f = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        local_t2p_l70_df915044d4_7 = value_7
        value_9 = local_t2p_l70_df915044d4_7
        value_10 = "formatError"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l71_410ee583b3_12 = value_12
        value_14 = local_t2p_l70_df915044d4_7
        value_15 = local_t2p_l71_410ee583b3_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l72_8a8b358134_16 = value_16
        value_18 = local_t2p_l72_8a8b358134_16
        value_19 = local_t2p_l70_df915044d4_7
        value_20 = local_t2p_l71_410ee583b3_12
        value_21 = local_t2p_l65_f9c133897b_0
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l69_b7c6e616fa_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l73_0c46b7f83c_25 = _Cell(value_25)
        value_27 = local_t2p_l73_0c46b7f83c_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2a55f6e1ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_2a55f6e1ec(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2a55f6e1ec"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
        local_t2p_l76_7abea40ec6_2 = local_t2p_l76_7abea40ec6_2._value if not local_t2p_l76_7abea40ec6_2._state else local_t2p_l76_7abea40ec6_2.get()
        local_t2p_l78_74f2c69a00_4 = local_t2p_l78_74f2c69a00_4._value if not local_t2p_l78_74f2c69a00_4._state else local_t2p_l78_74f2c69a00_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a55f6e1ec, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a55f6e1ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a55f6e1ec = True
    try:
        value_6 = local_t2p_l74_dfd2936577_0
        value_7 = local_t2p_l78_74f2c69a00_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l75_8904cfc5f1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l76_7abea40ec6_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l78_74f2c69a00_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_641da4930f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_34ecaa9ede = False
def fn____npm_cache_packages_e149b34141797f1bdf_34ecaa9ede(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, local_t2p_l82_620cd159b2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_34ecaa9ede"
    if not _by_value:
        local_t2p_l82_620cd159b2_3 = local_t2p_l82_620cd159b2_3._value if not local_t2p_l82_620cd159b2_3._state else local_t2p_l82_620cd159b2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_34ecaa9ede, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_34ecaa9ede:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_34ecaa9ede = True
    try:
        value_5 = local_t2p_l82_620cd159b2_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_2a55f6e1ec(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2a55f6e1ec, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2a55f6e1ec), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(mapper) => core.formatError(self, mapper)", False, True, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_29cd2175ed = False
def fn____npm_cache_packages_e149b34141797f1bdf_29cd2175ed(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, local_t2p_l86_e42fdd540d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29cd2175ed"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
        local_t2p_l86_e42fdd540d_3 = local_t2p_l86_e42fdd540d_3._value if not local_t2p_l86_e42fdd540d_3._state else local_t2p_l86_e42fdd540d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_29cd2175ed, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_29cd2175ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_29cd2175ed = True
    try:
        value_5 = local_t2p_l86_e42fdd540d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l83_8862fa430a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l84_b80febd6a6_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l86_e42fdd540d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_34ecaa9ede(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_84d8339cf8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_84d8339cf8(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, local_t2p_l90_7eadb0def4_3, local_t2p_l91_73f9084c56_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_84d8339cf8"
    if not _by_value:
        local_t2p_l87_b8501ed3b0_0 = local_t2p_l87_b8501ed3b0_0._value if not local_t2p_l87_b8501ed3b0_0._state else local_t2p_l87_b8501ed3b0_0.get()
        local_t2p_l91_73f9084c56_4 = local_t2p_l91_73f9084c56_4._value if not local_t2p_l91_73f9084c56_4._state else local_t2p_l91_73f9084c56_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_84d8339cf8, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_84d8339cf8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_84d8339cf8 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        local_t2p_l92_887e886a3b_7 = value_7
        value_9 = local_t2p_l92_887e886a3b_7
        value_10 = "flattenError"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l93_bae8f70828_12 = value_12
        value_14 = local_t2p_l92_887e886a3b_7
        value_15 = local_t2p_l93_bae8f70828_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l94_457d2acd90_16 = value_16
        value_18 = local_t2p_l94_457d2acd90_16
        value_19 = local_t2p_l92_887e886a3b_7
        value_20 = local_t2p_l93_bae8f70828_12
        value_21 = local_t2p_l87_b8501ed3b0_0
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l91_73f9084c56_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l95_83189293b8_25 = _Cell(value_25)
        value_27 = local_t2p_l95_83189293b8_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_663a59972e = False
def fn____npm_cache_packages_e149b34141797f1bdf_663a59972e(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, local_t2p_l98_fb80d8a83a_2, local_t2p_l99_92f082e013_3, local_t2p_l100_b145b592de_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_663a59972e"
    if not _by_value:
        local_t2p_l96_15cb31a92e_0 = local_t2p_l96_15cb31a92e_0._value if not local_t2p_l96_15cb31a92e_0._state else local_t2p_l96_15cb31a92e_0.get()
        local_t2p_l97_710aa6b62f_1 = local_t2p_l97_710aa6b62f_1._value if not local_t2p_l97_710aa6b62f_1._state else local_t2p_l97_710aa6b62f_1.get()
        local_t2p_l98_fb80d8a83a_2 = local_t2p_l98_fb80d8a83a_2._value if not local_t2p_l98_fb80d8a83a_2._state else local_t2p_l98_fb80d8a83a_2.get()
        local_t2p_l100_b145b592de_4 = local_t2p_l100_b145b592de_4._value if not local_t2p_l100_b145b592de_4._state else local_t2p_l100_b145b592de_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_663a59972e, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_663a59972e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_663a59972e = True
    try:
        value_6 = local_t2p_l96_15cb31a92e_0
        value_7 = local_t2p_l100_b145b592de_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l97_710aa6b62f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l98_fb80d8a83a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l100_b145b592de_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_84d8339cf8(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83e706debe = False
def fn____npm_cache_packages_e149b34141797f1bdf_83e706debe(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83e706debe"
    if not _by_value:
        local_t2p_l104_7e36effbcb_3 = local_t2p_l104_7e36effbcb_3._value if not local_t2p_l104_7e36effbcb_3._state else local_t2p_l104_7e36effbcb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83e706debe, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83e706debe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83e706debe = True
    try:
        value_5 = local_t2p_l104_7e36effbcb_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_663a59972e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_663a59972e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_663a59972e), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(mapper) => core.flattenError(self, mapper)", False, True, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd58389f2d = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd58389f2d(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd58389f2d"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
        local_t2p_l108_d9cd7b3475_3 = local_t2p_l108_d9cd7b3475_3._value if not local_t2p_l108_d9cd7b3475_3._state else local_t2p_l108_d9cd7b3475_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd58389f2d, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd58389f2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd58389f2d = True
    try:
        value_5 = local_t2p_l108_d9cd7b3475_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l105_94afa48e74_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l106_ce297db04e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l108_d9cd7b3475_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_83e706debe(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d8b4423872 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d8b4423872(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d8b4423872"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l113_2af19f2002_4 = local_t2p_l113_2af19f2002_4._value if not local_t2p_l113_2af19f2002_4._state else local_t2p_l113_2af19f2002_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8b4423872, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8b4423872:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8b4423872 = True
    try:
        value_6 = local_t2p_l109_9cb708f1bd_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "issues", True)
        local_t2p_l114_c1b047f1d0_7 = value_7
        value_9 = local_t2p_l114_c1b047f1d0_7
        value_10 = "push"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l115_7d3eede67d_12 = value_12
        value_14 = local_t2p_l114_c1b047f1d0_7
        value_15 = local_t2p_l115_7d3eede67d_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l116_1b5eaeac14_16 = value_16
        value_18 = local_t2p_l116_1b5eaeac14_16
        value_19 = local_t2p_l114_c1b047f1d0_7
        value_20 = local_t2p_l115_7d3eede67d_12
        value_21 = local_t2p_l113_2af19f2002_4
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l117_eddef7ff3e_23 = _Cell(value_23)
        value_25 = local_t2p_l117_eddef7ff3e_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        value_29 = local_t2p_l109_9cb708f1bd_0
        local_t2p_l118_0f6ac37989_29 = value_29
        value_31 = "message"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        local_t2p_l119_ee62bc8e3f_32 = value_32
        value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l120_83e9545801_34 = value_34
        value_36 = local_t2p_l120_83e9545801_34
        value_37 = "stringify"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l121_e79894b9e9_39 = value_39
        value_41 = local_t2p_l120_83e9545801_34
        value_42 = local_t2p_l121_e79894b9e9_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l122_6062ad4e09_43 = value_43
        value_45 = local_t2p_l122_6062ad4e09_43
        value_46 = local_t2p_l120_83e9545801_34
        value_47 = local_t2p_l121_e79894b9e9_39
        value_48 = local_t2p_l109_9cb708f1bd_0
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "issues", True)
        value_50 = _Cell(value_49)
        value_51 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_51 = value_51._value if not value_51._state else value_51.get()
        value_52 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_51, True)
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "jsonStringifyReplacer", True)
        value_54 = _Cell(value_53)
        value_55 = 2.0
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_50, value_54, value_57], 3)
        local_t2p_l123_b768544202_58 = _Cell(value_58)
        value_60 = local_t2p_l123_b768544202_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_61, True)
        value_63 = value_62
        local_t2p_l124_90f030d837_63 = value_63
        value_65 = local_t2p_l118_0f6ac37989_29
        value_66 = local_t2p_l119_ee62bc8e3f_32
        value_67 = local_t2p_l124_90f030d837_63
        value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_65, value_66, value_67, True, True)
        value_69 = local_t2p_l124_90f030d837_63
        value_70 = value_69
        value_71 = value_70
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_72
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_082c65252a = False
def fn____npm_cache_packages_e149b34141797f1bdf_082c65252a(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, local_t2p_l128_3a025aedb1_3, local_t2p_l129_56603719a4_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_082c65252a"
    if not _by_value:
        local_t2p_l125_dfc203f750_0 = local_t2p_l125_dfc203f750_0._value if not local_t2p_l125_dfc203f750_0._state else local_t2p_l125_dfc203f750_0.get()
        local_t2p_l126_a538c967b7_1 = local_t2p_l126_a538c967b7_1._value if not local_t2p_l126_a538c967b7_1._state else local_t2p_l126_a538c967b7_1.get()
        local_t2p_l127_ca7e0756c7_2 = local_t2p_l127_ca7e0756c7_2._value if not local_t2p_l127_ca7e0756c7_2._state else local_t2p_l127_ca7e0756c7_2.get()
        local_t2p_l129_56603719a4_4 = local_t2p_l129_56603719a4_4._value if not local_t2p_l129_56603719a4_4._state else local_t2p_l129_56603719a4_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_082c65252a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_082c65252a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_082c65252a = True
    try:
        value_6 = local_t2p_l125_dfc203f750_0
        value_7 = local_t2p_l129_56603719a4_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l126_a538c967b7_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l127_ca7e0756c7_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l129_56603719a4_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_d8b4423872(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_68dc995f03 = False
def fn____npm_cache_packages_e149b34141797f1bdf_68dc995f03(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_68dc995f03"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_3 = local_t2p_l133_93c8fd8dd5_3._value if not local_t2p_l133_93c8fd8dd5_3._state else local_t2p_l133_93c8fd8dd5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_68dc995f03, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_68dc995f03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_68dc995f03 = True
    try:
        value_5 = local_t2p_l133_93c8fd8dd5_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_082c65252a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_082c65252a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_082c65252a), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issue) => {\n        self.issues.push(issue);\n        self.message = JSON.stringify(self.issues, util.jsonStringifyReplacer, 2);\n    }", False, True, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e587dfd84d = False
def fn____npm_cache_packages_e149b34141797f1bdf_e587dfd84d(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e587dfd84d"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
        local_t2p_l135_096085a258_1 = local_t2p_l135_096085a258_1._value if not local_t2p_l135_096085a258_1._state else local_t2p_l135_096085a258_1.get()
        local_t2p_l137_81d478ef98_3 = local_t2p_l137_81d478ef98_3._value if not local_t2p_l137_81d478ef98_3._state else local_t2p_l137_81d478ef98_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e587dfd84d, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e587dfd84d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e587dfd84d = True
    try:
        value_5 = local_t2p_l137_81d478ef98_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l134_a802cd0be7_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l135_096085a258_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l137_81d478ef98_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_68dc995f03(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5d14756984 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5d14756984(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3, local_t2p_l142_7614050236_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5d14756984"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
        local_t2p_l142_7614050236_4 = local_t2p_l142_7614050236_4._value if not local_t2p_l142_7614050236_4._state else local_t2p_l142_7614050236_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d14756984, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d14756984:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d14756984 = True
    try:
        value_6 = local_t2p_l138_ca7e7b6362_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "issues", True)
        local_t2p_l143_6d81c35155_7 = value_7
        value_9 = local_t2p_l143_6d81c35155_7
        value_10 = "push"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l144_afba9a0f90_12 = value_12
        value_14 = local_t2p_l143_6d81c35155_7
        value_15 = local_t2p_l144_afba9a0f90_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l145_0cd52f4c23_16 = value_16
        value_18 = local_t2p_l145_0cd52f4c23_16
        value_19 = local_t2p_l143_6d81c35155_7
        value_20 = local_t2p_l144_afba9a0f90_12
        value_21 = _Vector([], 0)
        local_t2p_l146_e0c98ecf34_21 = _Cell(value_21)
        value_23 = local_t2p_l146_e0c98ecf34_21
        value_24 = local_t2p_l142_7614050236_4
        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_23, value_24, True)
        value_26 = local_t2p_l146_e0c98ecf34_21
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_27, True)
        value_29 = value_28
        value_30 = local_t2p_l138_ca7e7b6362_0
        local_t2p_l147_f90dc91665_30 = value_30
        value_32 = "message"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        local_t2p_l148_6d4368a803_33 = value_33
        value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l149_a3697c3e83_35 = value_35
        value_37 = local_t2p_l149_a3697c3e83_35
        value_38 = "stringify"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
        local_t2p_l150_e87f8ce08f_40 = value_40
        value_42 = local_t2p_l149_a3697c3e83_35
        value_43 = local_t2p_l150_e87f8ce08f_40
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
        local_t2p_l151_9fc4f6207a_44 = value_44
        value_46 = local_t2p_l151_9fc4f6207a_44
        value_47 = local_t2p_l149_a3697c3e83_35
        value_48 = local_t2p_l150_e87f8ce08f_40
        value_49 = local_t2p_l138_ca7e7b6362_0
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "issues", True)
        value_51 = _Cell(value_50)
        value_52 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_52, True)
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "jsonStringifyReplacer", True)
        value_55 = _Cell(value_54)
        value_56 = 2.0
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_51, value_55, value_58], 3)
        local_t2p_l152_3241db987f_59 = _Cell(value_59)
        value_61 = local_t2p_l152_3241db987f_59
        value_62 = value_61
        value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_62, True)
        value_64 = value_63
        local_t2p_l153_32630c5be0_64 = value_64
        value_66 = local_t2p_l147_f90dc91665_30
        value_67 = local_t2p_l148_6d4368a803_33
        value_68 = local_t2p_l153_32630c5be0_64
        value_69 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_66, value_67, value_68, True, True)
        value_70 = local_t2p_l153_32630c5be0_64
        value_71 = value_70
        value_72 = value_71
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_73
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_20a6bbb4b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_20a6bbb4b2(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3, local_t2p_l158_d72a5b5a82_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_20a6bbb4b2"
    if not _by_value:
        local_t2p_l154_d6377fcd0c_0 = local_t2p_l154_d6377fcd0c_0._value if not local_t2p_l154_d6377fcd0c_0._state else local_t2p_l154_d6377fcd0c_0.get()
        local_t2p_l155_a896252f35_1 = local_t2p_l155_a896252f35_1._value if not local_t2p_l155_a896252f35_1._state else local_t2p_l155_a896252f35_1.get()
        local_t2p_l156_cfe87aebb9_2 = local_t2p_l156_cfe87aebb9_2._value if not local_t2p_l156_cfe87aebb9_2._state else local_t2p_l156_cfe87aebb9_2.get()
        local_t2p_l158_d72a5b5a82_4 = local_t2p_l158_d72a5b5a82_4._value if not local_t2p_l158_d72a5b5a82_4._state else local_t2p_l158_d72a5b5a82_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_20a6bbb4b2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_20a6bbb4b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_20a6bbb4b2 = True
    try:
        value_6 = local_t2p_l154_d6377fcd0c_0
        value_7 = local_t2p_l158_d72a5b5a82_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l155_a896252f35_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l156_cfe87aebb9_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l158_d72a5b5a82_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_5d14756984(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e806b7549 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e806b7549(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e806b7549"
    if not _by_value:
        local_t2p_l162_8080691cd2_3 = local_t2p_l162_8080691cd2_3._value if not local_t2p_l162_8080691cd2_3._state else local_t2p_l162_8080691cd2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e806b7549, unit_ac2a4879f67a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e806b7549:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e806b7549 = True
    try:
        value_5 = local_t2p_l162_8080691cd2_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_20a6bbb4b2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_20a6bbb4b2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_20a6bbb4b2), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issues) => {\n        self.issues.push(...issues);\n        self.message = JSON.stringify(self.issues, util.jsonStringifyReplacer, 2);\n    }", False, True, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_adb3f1da1b = False
def fn____npm_cache_packages_e149b34141797f1bdf_adb3f1da1b(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_adb3f1da1b"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        local_t2p_l166_17780fbaaa_3 = local_t2p_l166_17780fbaaa_3._value if not local_t2p_l166_17780fbaaa_3._state else local_t2p_l166_17780fbaaa_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_adb3f1da1b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_adb3f1da1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_adb3f1da1b = True
    try:
        value_5 = local_t2p_l166_17780fbaaa_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l163_2b47db7f96_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l164_eedf7b2887_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l166_17780fbaaa_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_7e806b7549(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0b42d4e198 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0b42d4e198(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0b42d4e198"
    if not _by_value:
        local_t2p_l170_ee05324780_3 = local_t2p_l170_ee05324780_3._value if not local_t2p_l170_ee05324780_3._state else local_t2p_l170_ee05324780_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b42d4e198, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b42d4e198:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0b42d4e198 = True
    try:
        value_5 = local_t2p_l170_ee05324780_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "issues", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "length", True)
        value_8 = 0.0
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        return value_12
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_d68f24bba3(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d68f24bba3"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
        local_t2p_l173_06567c6827_2 = local_t2p_l173_06567c6827_2._value if not local_t2p_l173_06567c6827_2._state else local_t2p_l173_06567c6827_2.get()
        local_t2p_l174_40543aba3e_3 = local_t2p_l174_40543aba3e_3._value if not local_t2p_l174_40543aba3e_3._state else local_t2p_l174_40543aba3e_3.get()
    try:
        value_5 = local_t2p_l174_40543aba3e_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l171_a234491217_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l172_329f1406cf_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l173_06567c6827_2
        value_12 = fn____npm_cache_packages_e149b34141797f1bdf_0b42d4e198(state, value_6, value_8, value_10, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec2c0b9f59 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec2c0b9f59(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, local_t2p_l179_3f91bb9e57_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec2c0b9f59"
    if not _by_value:
        local_t2p_l178_3fae759af4_3 = local_t2p_l178_3fae759af4_3._value if not local_t2p_l178_3fae759af4_3._state else local_t2p_l178_3fae759af4_3.get()
        local_t2p_l179_3f91bb9e57_4 = local_t2p_l179_3f91bb9e57_4._value if not local_t2p_l179_3f91bb9e57_4._state else local_t2p_l179_3f91bb9e57_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec2c0b9f59, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec2c0b9f59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec2c0b9f59 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proto", False, True)
        local_t2p_l180_1b5db7117d_6 = value_6
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "$ZodError", "$ZodError", True)
        local_t2p_l181_d33c509333_9 = value_9
        value_11 = local_t2p_l181_d33c509333_9
        value_12 = "init"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l182_cadb927072_14 = value_14
        value_16 = local_t2p_l181_d33c509333_9
        value_17 = local_t2p_l182_cadb927072_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l183_c8ce4b4dfb_18 = value_18
        value_20 = local_t2p_l183_c8ce4b4dfb_18
        value_21 = local_t2p_l181_d33c509333_9
        value_22 = local_t2p_l182_cadb927072_14
        value_23 = local_t2p_l178_3fae759af4_3
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l179_3f91bb9e57_4
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_24, value_26], 2)
        local_t2p_l184_b59a86a168_27 = _Cell(value_27)
        value_29 = local_t2p_l184_b59a86a168_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_30, True)
        value_32 = value_31
        value_33 = local_t2p_l178_3fae759af4_3
        local_t2p_l185_cf50a3ed13_33 = value_33
        value_35 = "name"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        local_t2p_l186_9ff616a9ae_36 = value_36
        value_38 = "ZodError"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        local_t2p_l187_a8ac76b31e_39 = value_39
        value_41 = local_t2p_l185_cf50a3ed13_33
        value_42 = local_t2p_l186_9ff616a9ae_36
        value_43 = local_t2p_l187_a8ac76b31e_39
        value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_41, value_42, value_43, True, True)
        value_45 = local_t2p_l187_a8ac76b31e_39
        value_46 = value_45
        value_47 = value_46
        value_48 = local_t2p_l180_1b5db7117d_6
        value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l188_42f5e9db0d_49 = value_49
        value_51 = local_t2p_l188_42f5e9db0d_49
        value_52 = "getPrototypeOf"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
        local_t2p_l189_8a5c294126_54 = value_54
        value_56 = local_t2p_l188_42f5e9db0d_49
        value_57 = local_t2p_l189_8a5c294126_54
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
        local_t2p_l190_f685e4f0ec_58 = value_58
        value_60 = local_t2p_l190_f685e4f0ec_58
        value_61 = local_t2p_l188_42f5e9db0d_49
        value_62 = local_t2p_l189_8a5c294126_54
        value_63 = local_t2p_l178_3fae759af4_3
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_64], 1)
        local_t2p_l191_cb775d94fb_65 = _Cell(value_65)
        value_67 = local_t2p_l191_cb775d94fb_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_68, True)
        value_70 = value_69
        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_70, True)
        value_72 = state.global____npm_cache_packages_e149b34141797f1bdf_e04faae3e4
        value_72 = value_72._value if not value_72._state else value_72.get()
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, "_installedErrorProtos", True)
        local_t2p_l192_b4c235048b_73 = value_73
        value_75 = local_t2p_l192_b4c235048b_73
        value_76 = "has"
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
        value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_75, value_77, True)
        local_t2p_l193_447a231ebb_78 = value_78
        value_80 = local_t2p_l192_b4c235048b_73
        value_81 = local_t2p_l193_447a231ebb_78
        value_82 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_80, value_81, True)
        local_t2p_l194_cfeac37c04_82 = value_82
        value_84 = local_t2p_l194_cfeac37c04_82
        value_85 = local_t2p_l192_b4c235048b_73
        value_86 = local_t2p_l193_447a231ebb_78
        value_87 = local_t2p_l180_1b5db7117d_6
        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
        value_89 = _Cell(value_88)
        value_90 = _Vector([value_89], 1)
        local_t2p_l195_c327a541d6_90 = _Cell(value_90)
        value_92 = local_t2p_l195_c327a541d6_90
        value_93 = value_92
        value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_84, value_85, value_86, value_93, True)
        value_95 = value_94
        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95, True)
        if value_96:
            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_97
        else:
            pass
        value_98 = state.global____npm_cache_packages_e149b34141797f1bdf_e04faae3e4
        value_98 = value_98._value if not value_98._state else value_98.get()
        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_98, "_installedErrorProtos", True)
        local_t2p_l196_c7afb23433_99 = value_99
        value_101 = local_t2p_l196_c7afb23433_99
        value_102 = "add"
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
        value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_101, value_103, True)
        local_t2p_l197_205f8a75d2_104 = value_104
        value_106 = local_t2p_l196_c7afb23433_99
        value_107 = local_t2p_l197_205f8a75d2_104
        value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_106, value_107, True)
        local_t2p_l198_da5bf2b888_108 = value_108
        value_110 = local_t2p_l198_da5bf2b888_108
        value_111 = local_t2p_l196_c7afb23433_99
        value_112 = local_t2p_l197_205f8a75d2_104
        value_113 = local_t2p_l180_1b5db7117d_6
        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
        value_115 = _Cell(value_114)
        value_116 = _Vector([value_115], 1)
        local_t2p_l199_7c77063e68_116 = _Cell(value_116)
        value_118 = local_t2p_l199_7c77063e68_116
        value_119 = value_118
        value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_110, value_111, value_112, value_119, True)
        value_121 = value_120
        def value_122():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_122()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f), (state, ))
        value_123 = value_122()
        value_124 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_errors_js:795", "_lazyMethod", 3.0, "function _lazyMethod(proto, key, make) {\n    Object.defineProperty(proto, key, {\n        configurable: true,\n        enumerable: false,\n        get() {\n            const value = make(this);\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n            return value;\n        },\n        set(value) {\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n        },\n    });\n}", True, True, value_123, True)
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_126 = local_t2p_l180_1b5db7117d_6
        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
        value_128 = _Cell(value_127)
        value_129 = "format"
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        value_131 = _Cell(value_130)
        def value_132():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_29cd2175ed(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_132()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_29cd2175ed, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_29cd2175ed), (state, ))
        value_133 = value_132()
        value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(self) => (mapper) => core.formatError(self, mapper)", False, True, value_133, True)
        value_135 = _Cell(value_134)
        value_136 = _Vector([value_128, value_131, value_135], 3)
        local_t2p_l200_41909c15b8_136 = _Cell(value_136)
        value_138 = local_t2p_l200_41909c15b8_136
        value_139 = value_138
        value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_124, value_125, value_139, "_lazyMethod", True, True)
        def value_141():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_141()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f), (state, ))
        value_142 = value_141()
        value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_errors_js:795", "_lazyMethod", 3.0, "function _lazyMethod(proto, key, make) {\n    Object.defineProperty(proto, key, {\n        configurable: true,\n        enumerable: false,\n        get() {\n            const value = make(this);\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n            return value;\n        },\n        set(value) {\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n        },\n    });\n}", True, True, value_142, True)
        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_145 = local_t2p_l180_1b5db7117d_6
        value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145, True)
        value_147 = _Cell(value_146)
        value_148 = "flatten"
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
        value_150 = _Cell(value_149)
        def value_151():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_dd58389f2d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_151()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_dd58389f2d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_dd58389f2d), (state, ))
        value_152 = value_151()
        value_153 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(self) => (mapper) => core.flattenError(self, mapper)", False, True, value_152, True)
        value_154 = _Cell(value_153)
        value_155 = _Vector([value_147, value_150, value_154], 3)
        local_t2p_l201_6cec617665_155 = _Cell(value_155)
        value_157 = local_t2p_l201_6cec617665_155
        value_158 = value_157
        value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_143, value_144, value_158, "_lazyMethod", True, True)
        def value_160():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_160()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f), (state, ))
        value_161 = value_160()
        value_162 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_errors_js:795", "_lazyMethod", 3.0, "function _lazyMethod(proto, key, make) {\n    Object.defineProperty(proto, key, {\n        configurable: true,\n        enumerable: false,\n        get() {\n            const value = make(this);\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n            return value;\n        },\n        set(value) {\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n        },\n    });\n}", True, True, value_161, True)
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_164 = local_t2p_l180_1b5db7117d_6
        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
        value_166 = _Cell(value_165)
        value_167 = "addIssue"
        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
        value_169 = _Cell(value_168)
        def value_170():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_e587dfd84d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_170()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e587dfd84d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e587dfd84d), (state, ))
        value_171 = value_170()
        value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(self) => (issue) => {\n        self.issues.push(issue);\n        self.message = JSON.stringify(self.issues, util.jsonStringifyReplacer, 2);\n    }", False, True, value_171, True)
        value_173 = _Cell(value_172)
        value_174 = _Vector([value_166, value_169, value_173], 3)
        local_t2p_l202_29620d5fd4_174 = _Cell(value_174)
        value_176 = local_t2p_l202_29620d5fd4_174
        value_177 = value_176
        value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_162, value_163, value_177, "_lazyMethod", True, True)
        def value_179():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_179()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3a07348b4f), (state, ))
        value_180 = value_179()
        value_181 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_errors_js:795", "_lazyMethod", 3.0, "function _lazyMethod(proto, key, make) {\n    Object.defineProperty(proto, key, {\n        configurable: true,\n        enumerable: false,\n        get() {\n            const value = make(this);\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n            return value;\n        },\n        set(value) {\n            Object.defineProperty(this, key, { value, configurable: true, writable: true });\n        },\n    });\n}", True, True, value_180, True)
        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_183 = local_t2p_l180_1b5db7117d_6
        value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183, True)
        value_185 = _Cell(value_184)
        value_186 = "addIssues"
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
        value_188 = _Cell(value_187)
        def value_189():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_adb3f1da1b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_189()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_adb3f1da1b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_adb3f1da1b), (state, ))
        value_190 = value_189()
        value_191 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(self) => (issues) => {\n        self.issues.push(...issues);\n        self.message = JSON.stringify(self.issues, util.jsonStringifyReplacer, 2);\n    }", False, True, value_190, True)
        value_192 = _Cell(value_191)
        value_193 = _Vector([value_185, value_188, value_192], 3)
        local_t2p_l203_4e0e49947a_193 = _Cell(value_193)
        value_195 = local_t2p_l203_4e0e49947a_193
        value_196 = value_195
        value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_181, value_182, value_196, "_lazyMethod", True, True)
        value_198 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l204_5d2babe075_198 = value_198
        value_200 = local_t2p_l204_5d2babe075_198
        value_201 = "defineProperty"
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
        value_203 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_200, value_202, True)
        local_t2p_l205_1523613f66_203 = value_203
        value_205 = local_t2p_l204_5d2babe075_198
        value_206 = local_t2p_l205_1523613f66_203
        value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_205, value_206, True)
        local_t2p_l206_5d7f623191_207 = value_207
        value_209 = local_t2p_l206_5d7f623191_207
        value_210 = local_t2p_l204_5d2babe075_198
        value_211 = local_t2p_l205_1523613f66_203
        value_212 = local_t2p_l180_1b5db7117d_6
        value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212, True)
        value_214 = _Cell(value_213)
        value_215 = "isEmpty"
        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
        value_217 = _Cell(value_216)
        value_218 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l207_f203ca8f52_218 = value_218
        value_220 = local_t2p_l207_f203ca8f52_218
        value_221 = True
        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_221,))
        value_223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_220, "configurable", value_222, True)
        value_224 = local_t2p_l207_f203ca8f52_218
        value_225 = False
        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_225,))
        value_227 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_224, "enumerable", value_226, True)
        value_228 = local_t2p_l207_f203ca8f52_218
        def value_229():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_d68f24bba3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_229()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d68f24bba3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d68f24bba3), (state, ))
        value_230 = value_229()
        value_231 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "get() {\n            return this.issues.length === 0;\n        }", False, True, value_230, True)
        value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_228, "get", value_231, True)
        value_233 = local_t2p_l207_f203ca8f52_218
        value_234 = value_233
        value_235 = _Cell(value_234)
        value_236 = _Vector([value_214, value_217, value_235], 3)
        local_t2p_l208_22c452a454_236 = _Cell(value_236)
        value_238 = local_t2p_l208_22c452a454_236
        value_239 = value_238
        value_240 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_209, value_210, value_211, value_239, True)
        value_241 = value_240
        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_242
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5a9183970b = False
def fn____npm_cache_packages_e149b34141797f1bdf_5a9183970b(state, local_t2p_l209_724b6680cc_0, local_t2p_l210_0f00f135c2_1, local_t2p_l211_804722c2e7_2, local_t2p_l212_c44a312e45_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5a9183970b"
    if not _by_value:
        local_t2p_l209_724b6680cc_0 = local_t2p_l209_724b6680cc_0._value if not local_t2p_l209_724b6680cc_0._state else local_t2p_l209_724b6680cc_0.get()
        local_t2p_l210_0f00f135c2_1 = local_t2p_l210_0f00f135c2_1._value if not local_t2p_l210_0f00f135c2_1._state else local_t2p_l210_0f00f135c2_1.get()
        local_t2p_l212_c44a312e45_3 = local_t2p_l212_c44a312e45_3._value if not local_t2p_l212_c44a312e45_3._state else local_t2p_l212_c44a312e45_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a9183970b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a9183970b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a9183970b = True
    try:
        value_5 = local_t2p_l212_c44a312e45_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l209_724b6680cc_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l210_0f00f135c2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l212_c44a312e45_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l212_c44a312e45_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_ec2c0b9f59(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_6593b6b34f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6593b6b34f"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_a93ed4feed(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a93ed4feed"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8f682f885e
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_dc4177c824(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc4177c824"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d185139dfa
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_20f747eca4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_20f747eca4(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_20f747eca4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_20f747eca4, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_20f747eca4:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_20f747eca4 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_c6df14c153(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c6df14c153, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c6df14c153), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_727066e6ce(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_727066e6ce, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_727066e6ce), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_8d48d6f1ae
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_268259a9b3(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_268259a9b3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_268259a9b3), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_e94e9e2057(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e94e9e2057, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e94e9e2057), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e70f5a31f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e70f5a31f6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e70f5a31f6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e70f5a31f6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e70f5a31f6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e70f5a31f6 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_installedErrorProtos", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2239999a10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2239999a10(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2239999a10"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2239999a10, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2239999a10:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2239999a10 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "initializer", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a0ae0daba = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a0ae0daba(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a0ae0daba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a0ae0daba, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a0ae0daba:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a0ae0daba = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ZodError", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db48ca46ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_db48ca46ac(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db48ca46ac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db48ca46ac, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db48ca46ac:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db48ca46ac = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ZodRealError", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4733558e46 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4733558e46(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4733558e46"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4733558e46, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4733558e46:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4733558e46 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_958dc7467d(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_958dc7467d"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_20f747eca4(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
