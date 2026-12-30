# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998, unit_001fbc40a058, unit_05c5b9600a1d, unit_19a025ef17d0, unit_1ecf3afdf6fe, unit_232313f05355, unit_24be71d3a32a, unit_3b63b15b2615, unit_44e509802e36, unit_51fda80c043a, unit_5f1acd6a945c, unit_782ed6e3d340, unit_7b3fe7ddb961, unit_98aa1c93a33f, unit_a3ec58c45c64, unit_ac2a4879f67a, unit_ac97b36f10d7, unit_c145ccf070f2, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fe3700ffc78b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_1 as unit_001fbc40a058
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_d as unit_19a025ef17d0
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_0 as unit_1ecf3afdf6fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_c as unit_24be71d3a32a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_3 as unit_44e509802e36
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_5 as unit_782ed6e3d340
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_6 as unit_98aa1c93a33f
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_7 as unit_a3ec58c45c64
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_b as unit_c145ccf070f2
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_9 as unit_fe3700ffc78b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_2, True)
        local_t2p_l15_c11a0aeb31_3 = value_3
        value_5 = local_t2p_l15_c11a0aeb31_3
        value_6 = "$constructor"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_5, value_7, True)
        local_t2p_l16_0ee134e0ea_8 = value_8
        value_10 = local_t2p_l15_c11a0aeb31_3
        value_11 = local_t2p_l16_0ee134e0ea_8
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_11, True)
        local_t2p_l17_abcbcd630c_12 = value_12
        value_14 = local_t2p_l17_abcbcd630c_12
        value_15 = local_t2p_l15_c11a0aeb31_3
        value_16 = local_t2p_l16_0ee134e0ea_8
        value_17 = "$ZodCheck"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = _Cell(value_18)
        def value_20():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_20()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6), (state, ))
        value_21 = value_20()
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    var _a;\n    inst._zod ?? (inst._zod = {});\n    inst._zod.def = def;\n    (_a = inst._zod).onattach ?? (_a.onattach = []);\n}", False, True, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_19, value_23], 2)
        local_t2p_l18_8601e4b9fd_24 = _Cell(value_24)
        value_26 = local_t2p_l18_8601e4b9fd_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_14, value_15, value_16, value_27, True)
        value_29 = value_28
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_29, True)
        value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_9cfa64eddc
        value_31 = value_31._value if not value_31._state else value_31.get()
        def value_32():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_32()
            return _Function(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9, invoke, clone, state._function_code(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9), (state, ))
        value_33 = value_32()
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_whenHasSize", 1.0, "(payload) => {\n    const val = payload.value;\n    return !util.nullish(val) && val.size !== undefined;\n}", False, True, value_33, True)
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_34, True)
        value_36 = state.global____npm_cache_packages_e149b34141797f1bdf_96892c0266
        value_36 = value_36._value if not value_36._state else value_36.get()
        def value_37():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_37()
            return _Function(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901, invoke, clone, state._function_code(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901), (state, ))
        value_38 = value_37()
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_whenHasLength", 1.0, "(payload) => {\n    const val = payload.value;\n    return !util.nullish(val) && val.length !== undefined;\n}", False, True, value_38, True)
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_39, True)
        value_41 = state.global____npm_cache_packages_e149b34141797f1bdf_bef6bccabc
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l19_4c1a73dcb3_42 = value_42
        value_44 = local_t2p_l19_4c1a73dcb3_42
        value_45 = "number"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "number", value_46, True)
        value_48 = local_t2p_l19_4c1a73dcb3_42
        value_49 = "bigint"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_48, "bigint", value_50, True)
        value_52 = local_t2p_l19_4c1a73dcb3_42
        value_53 = "date"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_52, "object", value_54, True)
        value_56 = local_t2p_l19_4c1a73dcb3_42
        value_57 = value_56
        value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_57, True)
        value_59 = state.global____npm_cache_packages_e149b34141797f1bdf_161d37c9f5
        value_59 = value_59._value if not value_59._state else value_59.get()
        value_60 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_60 = value_60._value if not value_60._state else value_60.get()
        value_61 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_60, True)
        local_t2p_l20_414de710bd_61 = value_61
        value_63 = local_t2p_l20_414de710bd_61
        value_64 = "$constructor"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_63, value_65, True)
        local_t2p_l21_5df930dc86_66 = value_66
        value_68 = local_t2p_l20_414de710bd_61
        value_69 = local_t2p_l21_5df930dc86_66
        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_68, value_69, True)
        local_t2p_l22_ac72df1520_70 = value_70
        value_72 = local_t2p_l22_ac72df1520_70
        value_73 = local_t2p_l20_414de710bd_61
        value_74 = local_t2p_l21_5df930dc86_66
        value_75 = "$ZodCheckLessThan"
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
        value_77 = _Cell(value_76)
        def value_78():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_78()
            return _Function(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b, invoke, clone, state._function_code(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b), (state, ))
        value_79 = value_78()
        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const origin = numericOriginMap[typeof def.value];\n    inst._zod.check = (payload) => {\n        if (def.inclusive ? payload.value <= def.value : payload.value < def.value) {\n            return;\n        }\n        payload.issues.push({\n            origin: numericOriginMap[typeof payload.value] ?? origin,\n            code: \"too_big\",\n            maximum: typeof def.value === \"object\" ? def.value.getTime() : def.value,\n            input: payload.value,\n            inclusive: def.inclusive,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_79, True)
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_77, value_81], 2)
        local_t2p_l23_70c7383ef8_82 = _Cell(value_82)
        value_84 = local_t2p_l23_70c7383ef8_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_72, value_73, value_74, value_85, True)
        value_87 = value_86
        value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_87, True)
        value_89 = state.global____npm_cache_packages_e149b34141797f1bdf_92cc225bb4
        value_89 = value_89._value if not value_89._state else value_89.get()
        value_90 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_90 = value_90._value if not value_90._state else value_90.get()
        value_91 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_90, True)
        local_t2p_l24_80c640f929_91 = value_91
        value_93 = local_t2p_l24_80c640f929_91
        value_94 = "$constructor"
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_93, value_95, True)
        local_t2p_l25_e68f9c066f_96 = value_96
        value_98 = local_t2p_l24_80c640f929_91
        value_99 = local_t2p_l25_e68f9c066f_96
        value_100 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_98, value_99, True)
        local_t2p_l26_3953cfda15_100 = value_100
        value_102 = local_t2p_l26_3953cfda15_100
        value_103 = local_t2p_l24_80c640f929_91
        value_104 = local_t2p_l25_e68f9c066f_96
        value_105 = "$ZodCheckGreaterThan"
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
        value_107 = _Cell(value_106)
        def value_108():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_7463801738(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_108()
            return _Function(unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_7463801738, invoke, clone, state._function_code(unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_7463801738), (state, ))
        value_109 = value_108()
        value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const origin = numericOriginMap[typeof def.value];\n    inst._zod.check = (payload) => {\n        if (def.inclusive ? payload.value >= def.value : payload.value > def.value) {\n            return;\n        }\n        payload.issues.push({\n            origin: numericOriginMap[typeof payload.value] ?? origin,\n            code: \"too_small\",\n            minimum: typeof def.value === \"object\" ? def.value.getTime() : def.value,\n            input: payload.value,\n            inclusive: def.inclusive,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_109, True)
        value_111 = _Cell(value_110)
        value_112 = _Vector([value_107, value_111], 2)
        local_t2p_l27_bbe1d21ecf_112 = _Cell(value_112)
        value_114 = local_t2p_l27_bbe1d21ecf_112
        value_115 = value_114
        value_116 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_102, value_103, value_104, value_115, True)
        value_117 = value_116
        value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_117, True)
        value_119 = state.global____npm_cache_packages_e149b34141797f1bdf_2b50fbc14c
        value_119 = value_119._value if not value_119._state else value_119.get()
        value_120 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_120 = value_120._value if not value_120._state else value_120.get()
        value_121 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_120, True)
        local_t2p_l28_fa5f01525c_121 = value_121
        value_123 = local_t2p_l28_fa5f01525c_121
        value_124 = "$constructor"
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
        value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_123, value_125, True)
        local_t2p_l29_4c5d1997b2_126 = value_126
        value_128 = local_t2p_l28_fa5f01525c_121
        value_129 = local_t2p_l29_4c5d1997b2_126
        value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_128, value_129, True)
        local_t2p_l30_f4b3324412_130 = value_130
        value_132 = local_t2p_l30_f4b3324412_130
        value_133 = local_t2p_l28_fa5f01525c_121
        value_134 = local_t2p_l29_4c5d1997b2_126
        value_135 = "$ZodCheckMultipleOf"
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
        value_137 = _Cell(value_136)
        def value_138():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_138()
            return _Function(unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673, invoke, clone, state._function_code(unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673), (state, ))
        value_139 = value_138()
        value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    inst._zod.check = (payload) => {\n        if (typeof payload.value !== typeof def.value)\n            throw new Error(\"Cannot mix number and bigint in multiple_of check.\");\n        const isMultiple = typeof payload.value === \"bigint\"\n            ? // `value % 0n` throws, and nothing is a multiple of zero — the number branch already fails this way via NaN\n                def.value !== BigInt(0) && payload.value % def.value === BigInt(0)\n            : util.floatSafeRemainder(payload.value, def.value) === 0;\n        if (isMultiple)\n            return;\n        payload.issues.push({\n            origin: typeof payload.value,\n            code: \"not_multiple_of\",\n            divisor: def.value,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_139, True)
        value_141 = _Cell(value_140)
        value_142 = _Vector([value_137, value_141], 2)
        local_t2p_l31_c45a39a612_142 = _Cell(value_142)
        value_144 = local_t2p_l31_c45a39a612_142
        value_145 = value_144
        value_146 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_132, value_133, value_134, value_145, True)
        value_147 = value_146
        value_148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_147, True)
        value_149 = state.global____npm_cache_packages_e149b34141797f1bdf_c025ea91e1
        value_149 = value_149._value if not value_149._state else value_149.get()
        value_150 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_150 = value_150._value if not value_150._state else value_150.get()
        value_151 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_150, True)
        local_t2p_l32_adacdc6612_151 = value_151
        value_153 = local_t2p_l32_adacdc6612_151
        value_154 = "$constructor"
        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
        value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_153, value_155, True)
        local_t2p_l33_2273933e52_156 = value_156
        value_158 = local_t2p_l32_adacdc6612_151
        value_159 = local_t2p_l33_2273933e52_156
        value_160 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_158, value_159, True)
        local_t2p_l34_ff37ecc8ca_160 = value_160
        value_162 = local_t2p_l34_ff37ecc8ca_160
        value_163 = local_t2p_l32_adacdc6612_151
        value_164 = local_t2p_l33_2273933e52_156
        value_165 = "$ZodCheckNumberFormat"
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
        value_167 = _Cell(value_166)
        def value_168():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_168()
            return _Function(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f, invoke, clone, state._function_code(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f), (state, ))
        value_169 = value_168()
        value_170 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def); // no format checks\n    def.format = def.format || \"float64\";\n    const isInt = def.format?.includes(\"int\");\n    const origin = isInt ? \"int\" : \"number\";\n    const [minimum, maximum] = util.NUMBER_FORMAT_RANGES[def.format];\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        if (isInt) {\n            if (!Number.isInteger(input)) {\n                // invalid_format issue\n                // payload.issues.push({\n                //   expected: def.format,\n                //   format: def.format,\n                //   code: \"invalid_format\",\n                //   input,\n                //   inst,\n                // });\n                // invalid_type issue\n                payload.issues.push({\n                    expected: origin,\n                    format: def.format,\n                    code: \"invalid_type\",\n                    continue: false,\n                    input,\n                    inst,\n                });\n                return;\n                // not_multiple_of issue\n                // payload.issues.push({\n                //   code: \"not_multiple_of\",\n                //   origin: \"number\",\n                //   input,\n                //   inst,\n                //   divisor: 1,\n                // });\n            }\n            if (!Number.isSafeInteger(input)) {\n                if (input > 0) {\n                    // too_big\n                    payload.issues.push({\n                        input,\n                        code: \"too_big\",\n                        maximum: Number.MAX_SAFE_INTEGER,\n                        note: \"Integers must be within the safe integer range.\",\n                        inst,\n                        origin,\n                        inclusive: true,\n                        continue: !def.abort,\n                    });\n                }\n                else {\n                    // too_small\n                    payload.issues.push({\n                        input,\n                        code: \"too_small\",\n                        minimum: Number.MIN_SAFE_INTEGER,\n                        note: \"Integers must be within the safe integer range.\",\n                        inst,\n                        origin,\n                        inclusive: true,\n                        continue: !def.abort,\n                    });\n                }\n                return;\n            }\n        }\n        if (input < minimum) {\n            payload.issues.push({\n                origin: \"number\",\n                input,\n                code: \"too_small\",\n                minimum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n        if (input > maximum) {\n            payload.issues.push({\n                origin: \"number\",\n                input,\n                code: \"too_big\",\n                maximum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    };\n}", False, True, value_169, True)
        value_171 = _Cell(value_170)
        value_172 = _Vector([value_167, value_171], 2)
        local_t2p_l35_b2aa569bbd_172 = _Cell(value_172)
        value_174 = local_t2p_l35_b2aa569bbd_172
        value_175 = value_174
        value_176 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_162, value_163, value_164, value_175, True)
        value_177 = value_176
        value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_149, value_177, True)
        value_179 = state.global____npm_cache_packages_e149b34141797f1bdf_99231a9a88
        value_179 = value_179._value if not value_179._state else value_179.get()
        value_180 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_180 = value_180._value if not value_180._state else value_180.get()
        value_181 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_180, True)
        local_t2p_l36_817f2a98e4_181 = value_181
        value_183 = local_t2p_l36_817f2a98e4_181
        value_184 = "$constructor"
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
        value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_183, value_185, True)
        local_t2p_l37_91a9f6584d_186 = value_186
        value_188 = local_t2p_l36_817f2a98e4_181
        value_189 = local_t2p_l37_91a9f6584d_186
        value_190 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_188, value_189, True)
        local_t2p_l38_1ba6fabe56_190 = value_190
        value_192 = local_t2p_l38_1ba6fabe56_190
        value_193 = local_t2p_l36_817f2a98e4_181
        value_194 = local_t2p_l37_91a9f6584d_186
        value_195 = "$ZodCheckBigIntFormat"
        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
        value_197 = _Cell(value_196)
        def value_198():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_198()
            return _Function(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c, invoke, clone, state._function_code(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c), (state, ))
        value_199 = value_198()
        value_200 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def); // no format checks\n    const [minimum, maximum] = util.BIGINT_FORMAT_RANGES[def.format];\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        if (input < minimum) {\n            payload.issues.push({\n                origin: \"bigint\",\n                input,\n                code: \"too_small\",\n                minimum: minimum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n        if (input > maximum) {\n            payload.issues.push({\n                origin: \"bigint\",\n                input,\n                code: \"too_big\",\n                maximum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    };\n}", False, True, value_199, True)
        value_201 = _Cell(value_200)
        value_202 = _Vector([value_197, value_201], 2)
        local_t2p_l39_f5e4bdac94_202 = _Cell(value_202)
        value_204 = local_t2p_l39_f5e4bdac94_202
        value_205 = value_204
        value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_192, value_193, value_194, value_205, True)
        value_207 = value_206
        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_179, value_207, True)
        value_209 = state.global____npm_cache_packages_e149b34141797f1bdf_266bb858a8
        value_209 = value_209._value if not value_209._state else value_209.get()
        value_210 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_210 = value_210._value if not value_210._state else value_210.get()
        value_211 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_210, True)
        local_t2p_l40_8779ef86a9_211 = value_211
        value_213 = local_t2p_l40_8779ef86a9_211
        value_214 = "$constructor"
        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
        value_216 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_213, value_215, True)
        local_t2p_l41_2e65edf862_216 = value_216
        value_218 = local_t2p_l40_8779ef86a9_211
        value_219 = local_t2p_l41_2e65edf862_216
        value_220 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_218, value_219, True)
        local_t2p_l42_cf6373f4d7_220 = value_220
        value_222 = local_t2p_l42_cf6373f4d7_220
        value_223 = local_t2p_l40_8779ef86a9_211
        value_224 = local_t2p_l41_2e65edf862_216
        value_225 = "$ZodCheckMaxSize"
        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
        value_227 = _Cell(value_226)
        def value_228():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_228()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba), (state, ))
        value_229 = value_228()
        value_230 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasSize);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const size = input.size;\n        if (size <= def.maximum)\n            return;\n        payload.issues.push({\n            origin: util.getSizableOrigin(input),\n            code: \"too_big\",\n            maximum: def.maximum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_229, True)
        value_231 = _Cell(value_230)
        value_232 = _Vector([value_227, value_231], 2)
        local_t2p_l43_afdf41e8b9_232 = _Cell(value_232)
        value_234 = local_t2p_l43_afdf41e8b9_232
        value_235 = value_234
        value_236 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_222, value_223, value_224, value_235, True)
        value_237 = value_236
        value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_237, True)
        value_239 = state.global____npm_cache_packages_e149b34141797f1bdf_d07f18a2d0
        value_239 = value_239._value if not value_239._state else value_239.get()
        value_240 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_240 = value_240._value if not value_240._state else value_240.get()
        value_241 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_240, True)
        local_t2p_l44_98e87f3811_241 = value_241
        value_243 = local_t2p_l44_98e87f3811_241
        value_244 = "$constructor"
        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
        value_246 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_243, value_245, True)
        local_t2p_l45_43479e4ff3_246 = value_246
        value_248 = local_t2p_l44_98e87f3811_241
        value_249 = local_t2p_l45_43479e4ff3_246
        value_250 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_248, value_249, True)
        local_t2p_l46_1d7e83e9bb_250 = value_250
        value_252 = local_t2p_l46_1d7e83e9bb_250
        value_253 = local_t2p_l44_98e87f3811_241
        value_254 = local_t2p_l45_43479e4ff3_246
        value_255 = "$ZodCheckMinSize"
        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
        value_257 = _Cell(value_256)
        def value_258():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_258()
            return _Function(unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d, invoke, clone, state._function_code(unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d), (state, ))
        value_259 = value_258()
        value_260 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasSize);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const size = input.size;\n        if (size >= def.minimum)\n            return;\n        payload.issues.push({\n            origin: util.getSizableOrigin(input),\n            code: \"too_small\",\n            minimum: def.minimum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_259, True)
        value_261 = _Cell(value_260)
        value_262 = _Vector([value_257, value_261], 2)
        local_t2p_l47_e24738c294_262 = _Cell(value_262)
        value_264 = local_t2p_l47_e24738c294_262
        value_265 = value_264
        value_266 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_252, value_253, value_254, value_265, True)
        value_267 = value_266
        value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_239, value_267, True)
        value_269 = state.global____npm_cache_packages_e149b34141797f1bdf_ddd22a67ca
        value_269 = value_269._value if not value_269._state else value_269.get()
        value_270 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_270 = value_270._value if not value_270._state else value_270.get()
        value_271 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_270, True)
        local_t2p_l48_6e13c3f6c3_271 = value_271
        value_273 = local_t2p_l48_6e13c3f6c3_271
        value_274 = "$constructor"
        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
        value_276 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_273, value_275, True)
        local_t2p_l49_dfa465f779_276 = value_276
        value_278 = local_t2p_l48_6e13c3f6c3_271
        value_279 = local_t2p_l49_dfa465f779_276
        value_280 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_278, value_279, True)
        local_t2p_l50_a93244f920_280 = value_280
        value_282 = local_t2p_l50_a93244f920_280
        value_283 = local_t2p_l48_6e13c3f6c3_271
        value_284 = local_t2p_l49_dfa465f779_276
        value_285 = "$ZodCheckSizeEquals"
        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
        value_287 = _Cell(value_286)
        def value_288():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_0e5f560a56(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_288()
            return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_0e5f560a56, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_0e5f560a56), (state, ))
        value_289 = value_288()
        value_290 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasSize);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const size = input.size;\n        if (size === def.size)\n            return;\n        const tooBig = size > def.size;\n        payload.issues.push({\n            origin: util.getSizableOrigin(input),\n            ...(tooBig ? { code: \"too_big\", maximum: def.size } : { code: \"too_small\", minimum: def.size }),\n            inclusive: true,\n            exact: true,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_289, True)
        value_291 = _Cell(value_290)
        value_292 = _Vector([value_287, value_291], 2)
        local_t2p_l51_495981ac44_292 = _Cell(value_292)
        value_294 = local_t2p_l51_495981ac44_292
        value_295 = value_294
        value_296 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_282, value_283, value_284, value_295, True)
        value_297 = value_296
        value_298 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_269, value_297, True)
        value_299 = state.global____npm_cache_packages_e149b34141797f1bdf_10e5903ed0
        value_299 = value_299._value if not value_299._state else value_299.get()
        value_300 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_300 = value_300._value if not value_300._state else value_300.get()
        value_301 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_300, True)
        local_t2p_l52_4223434bf1_301 = value_301
        value_303 = local_t2p_l52_4223434bf1_301
        value_304 = "$constructor"
        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
        value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_303, value_305, True)
        local_t2p_l53_5fc9cb59f5_306 = value_306
        value_308 = local_t2p_l52_4223434bf1_301
        value_309 = local_t2p_l53_5fc9cb59f5_306
        value_310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_308, value_309, True)
        local_t2p_l54_0591951947_310 = value_310
        value_312 = local_t2p_l54_0591951947_310
        value_313 = local_t2p_l52_4223434bf1_301
        value_314 = local_t2p_l53_5fc9cb59f5_306
        value_315 = "$ZodCheckMaxLength"
        value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_315,))
        value_317 = _Cell(value_316)
        def value_318():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_97497db677(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_318()
            return _Function(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_97497db677, invoke, clone, state._function_code(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_97497db677), (state, ))
        value_319 = value_318()
        value_320 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasLength);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const units = input.length;\n        // Strings are measured in Unicode code points, not UTF-16 units. A code point is at most two units, so a string that already fits in units fits in code points; only an overflow has to be counted.\n        const length = typeof input === \"string\" && units > def.maximum ? util.codePointLength(input) : units;\n        if (length <= def.maximum)\n            return;\n        const origin = util.getLengthableOrigin(input);\n        payload.issues.push({\n            origin,\n            code: \"too_big\",\n            maximum: def.maximum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_319, True)
        value_321 = _Cell(value_320)
        value_322 = _Vector([value_317, value_321], 2)
        local_t2p_l55_88de113ff7_322 = _Cell(value_322)
        value_324 = local_t2p_l55_88de113ff7_322
        value_325 = value_324
        value_326 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_312, value_313, value_314, value_325, True)
        value_327 = value_326
        value_328 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_299, value_327, True)
        value_329 = state.global____npm_cache_packages_e149b34141797f1bdf_7762d41aaa
        value_329 = value_329._value if not value_329._state else value_329.get()
        value_330 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_330 = value_330._value if not value_330._state else value_330.get()
        value_331 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_330, True)
        local_t2p_l56_3eec12e389_331 = value_331
        value_333 = local_t2p_l56_3eec12e389_331
        value_334 = "$constructor"
        value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_334,))
        value_336 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_333, value_335, True)
        local_t2p_l57_b6d032597d_336 = value_336
        value_338 = local_t2p_l56_3eec12e389_331
        value_339 = local_t2p_l57_b6d032597d_336
        value_340 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_338, value_339, True)
        local_t2p_l58_6c79e4146d_340 = value_340
        value_342 = local_t2p_l58_6c79e4146d_340
        value_343 = local_t2p_l56_3eec12e389_331
        value_344 = local_t2p_l57_b6d032597d_336
        value_345 = "$ZodCheckMinLength"
        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
        value_347 = _Cell(value_346)
        def value_348():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_5bb29d2273(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_348()
            return _Function(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_5bb29d2273, invoke, clone, state._function_code(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_5bb29d2273), (state, ))
        value_349 = value_348()
        value_350 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasLength);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const units = input.length;\n        // A code point is one or two UTF-16 units, so fewer units than the floor can never reach it and twice the floor always clears it. Only in between is the exact count in doubt.\n        const length = typeof input === \"string\" && units >= def.minimum && units < def.minimum * 2\n            ? util.codePointLength(input)\n            : units;\n        if (length >= def.minimum)\n            return;\n        const origin = util.getLengthableOrigin(input);\n        payload.issues.push({\n            origin,\n            code: \"too_small\",\n            minimum: def.minimum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_349, True)
        value_351 = _Cell(value_350)
        value_352 = _Vector([value_347, value_351], 2)
        local_t2p_l59_1390630493_352 = _Cell(value_352)
        value_354 = local_t2p_l59_1390630493_352
        value_355 = value_354
        value_356 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_342, value_343, value_344, value_355, True)
        value_357 = value_356
        value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_329, value_357, True)
        value_359 = state.global____npm_cache_packages_e149b34141797f1bdf_5c1dae0cd5
        value_359 = value_359._value if not value_359._state else value_359.get()
        value_360 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_360 = value_360._value if not value_360._state else value_360.get()
        value_361 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_360, True)
        local_t2p_l60_9f8a8b22eb_361 = value_361
        value_363 = local_t2p_l60_9f8a8b22eb_361
        value_364 = "$constructor"
        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_364,))
        value_366 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_363, value_365, True)
        local_t2p_l61_2f58a2b6a6_366 = value_366
        value_368 = local_t2p_l60_9f8a8b22eb_361
        value_369 = local_t2p_l61_2f58a2b6a6_366
        value_370 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_368, value_369, True)
        local_t2p_l62_b3013a9588_370 = value_370
        value_372 = local_t2p_l62_b3013a9588_370
        value_373 = local_t2p_l60_9f8a8b22eb_361
        value_374 = local_t2p_l61_2f58a2b6a6_366
        value_375 = "$ZodCheckLengthEquals"
        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
        value_377 = _Cell(value_376)
        def value_378():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_888442d2e5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_378()
            return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_888442d2e5, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_888442d2e5), (state, ))
        value_379 = value_378()
        value_380 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasLength);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const units = input.length;\n        // A code point is one or two UTF-16 units, so outside `[length, length * 2]` units the target is missed either way — and missed in the same direction in both measures.\n        const length = typeof input === \"string\" && units >= def.length && units <= def.length * 2\n            ? util.codePointLength(input)\n            : units;\n        if (length === def.length)\n            return;\n        const origin = util.getLengthableOrigin(input);\n        const tooBig = length > def.length;\n        payload.issues.push({\n            origin,\n            ...(tooBig ? { code: \"too_big\", maximum: def.length } : { code: \"too_small\", minimum: def.length }),\n            inclusive: true,\n            exact: true,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_379, True)
        value_381 = _Cell(value_380)
        value_382 = _Vector([value_377, value_381], 2)
        local_t2p_l63_db453540ac_382 = _Cell(value_382)
        value_384 = local_t2p_l63_db453540ac_382
        value_385 = value_384
        value_386 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_372, value_373, value_374, value_385, True)
        value_387 = value_386
        value_388 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_359, value_387, True)
        value_389 = state.global____npm_cache_packages_e149b34141797f1bdf_e24e17c973
        value_389 = value_389._value if not value_389._state else value_389.get()
        value_390 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_390 = value_390._value if not value_390._state else value_390.get()
        value_391 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_390, True)
        local_t2p_l64_adcd6ff785_391 = value_391
        value_393 = local_t2p_l64_adcd6ff785_391
        value_394 = "$constructor"
        value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
        value_396 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_393, value_395, True)
        local_t2p_l65_f9c133897b_396 = value_396
        value_398 = local_t2p_l64_adcd6ff785_391
        value_399 = local_t2p_l65_f9c133897b_396
        value_400 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_398, value_399, True)
        local_t2p_l66_5e235f308e_400 = value_400
        value_402 = local_t2p_l66_5e235f308e_400
        value_403 = local_t2p_l64_adcd6ff785_391
        value_404 = local_t2p_l65_f9c133897b_396
        value_405 = "$ZodCheckStringFormat"
        value_406 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_405,))
        value_407 = _Cell(value_406)
        def value_408():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_408()
            return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53), (state, ))
        value_409 = value_408()
        value_410 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    var _a, _b;\n    $ZodCheck.init(inst, def);\n    if (def.pattern)\n        (_a = inst._zod).check ?? (_a.check = (payload) => {\n            def.pattern.lastIndex = 0;\n            if (def.pattern.test(payload.value))\n                return;\n            payload.issues.push({\n                origin: \"string\",\n                code: \"invalid_format\",\n                format: def.format,\n                input: payload.value,\n                ...(def.pattern ? { pattern: def.pattern.toString() } : {}),\n                inst,\n                continue: !def.abort,\n            });\n        });\n    else\n        (_b = inst._zod).check ?? (_b.check = () => { });\n}", False, True, value_409, True)
        value_411 = _Cell(value_410)
        value_412 = _Vector([value_407, value_411], 2)
        local_t2p_l67_c324e1f797_412 = _Cell(value_412)
        value_414 = local_t2p_l67_c324e1f797_412
        value_415 = value_414
        value_416 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_402, value_403, value_404, value_415, True)
        value_417 = value_416
        value_418 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_389, value_417, True)
        value_419 = state.global____npm_cache_packages_e149b34141797f1bdf_30d38e177b
        value_419 = value_419._value if not value_419._state else value_419.get()
        value_420 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_420 = value_420._value if not value_420._state else value_420.get()
        value_421 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_420, True)
        local_t2p_l68_7c1e8a52bd_421 = value_421
        value_423 = local_t2p_l68_7c1e8a52bd_421
        value_424 = "$constructor"
        value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_424,))
        value_426 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_423, value_425, True)
        local_t2p_l69_b7c6e616fa_426 = value_426
        value_428 = local_t2p_l68_7c1e8a52bd_421
        value_429 = local_t2p_l69_b7c6e616fa_426
        value_430 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_428, value_429, True)
        local_t2p_l70_df915044d4_430 = value_430
        value_432 = local_t2p_l70_df915044d4_430
        value_433 = local_t2p_l68_7c1e8a52bd_421
        value_434 = local_t2p_l69_b7c6e616fa_426
        value_435 = "$ZodCheckRegex"
        value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_435,))
        value_437 = _Cell(value_436)
        def value_438():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_4e60fadfc4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_438()
            return _Function(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_4e60fadfc4, invoke, clone, state._function_code(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_4e60fadfc4), (state, ))
        value_439 = value_438()
        value_440 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheckStringFormat.init(inst, def);\n    inst._zod.check = (payload) => {\n        def.pattern.lastIndex = 0;\n        if (def.pattern.test(payload.value))\n            return;\n        payload.issues.push({\n            origin: \"string\",\n            code: \"invalid_format\",\n            format: \"regex\",\n            input: payload.value,\n            pattern: def.pattern.toString(),\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_439, True)
        value_441 = _Cell(value_440)
        value_442 = _Vector([value_437, value_441], 2)
        local_t2p_l71_410ee583b3_442 = _Cell(value_442)
        value_444 = local_t2p_l71_410ee583b3_442
        value_445 = value_444
        value_446 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_432, value_433, value_434, value_445, True)
        value_447 = value_446
        value_448 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_419, value_447, True)
        value_449 = state.global____npm_cache_packages_e149b34141797f1bdf_cfa366087c
        value_449 = value_449._value if not value_449._state else value_449.get()
        value_450 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_450 = value_450._value if not value_450._state else value_450.get()
        value_451 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_450, True)
        local_t2p_l72_8a8b358134_451 = value_451
        value_453 = local_t2p_l72_8a8b358134_451
        value_454 = "$constructor"
        value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
        value_456 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_453, value_455, True)
        local_t2p_l73_0c46b7f83c_456 = value_456
        value_458 = local_t2p_l72_8a8b358134_451
        value_459 = local_t2p_l73_0c46b7f83c_456
        value_460 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_458, value_459, True)
        local_t2p_l74_dfd2936577_460 = value_460
        value_462 = local_t2p_l74_dfd2936577_460
        value_463 = local_t2p_l72_8a8b358134_451
        value_464 = local_t2p_l73_0c46b7f83c_456
        value_465 = "$ZodCheckLowerCase"
        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_465,))
        value_467 = _Cell(value_466)
        def value_468():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_468()
            return _Function(unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10, invoke, clone, state._function_code(unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10), (state, ))
        value_469 = value_468()
        value_470 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    def.pattern ?? (def.pattern = regexes.lowercase);\n    $ZodCheckStringFormat.init(inst, def);\n}", False, True, value_469, True)
        value_471 = _Cell(value_470)
        value_472 = _Vector([value_467, value_471], 2)
        local_t2p_l75_8904cfc5f1_472 = _Cell(value_472)
        value_474 = local_t2p_l75_8904cfc5f1_472
        value_475 = value_474
        value_476 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_462, value_463, value_464, value_475, True)
        value_477 = value_476
        value_478 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_449, value_477, True)
        value_479 = state.global____npm_cache_packages_e149b34141797f1bdf_4f643ced57
        value_479 = value_479._value if not value_479._state else value_479.get()
        value_480 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_480 = value_480._value if not value_480._state else value_480.get()
        value_481 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_480, True)
        local_t2p_l76_7abea40ec6_481 = value_481
        value_483 = local_t2p_l76_7abea40ec6_481
        value_484 = "$constructor"
        value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_484,))
        value_486 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_483, value_485, True)
        local_t2p_l77_93acd82ba8_486 = value_486
        value_488 = local_t2p_l76_7abea40ec6_481
        value_489 = local_t2p_l77_93acd82ba8_486
        value_490 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_488, value_489, True)
        local_t2p_l78_74f2c69a00_490 = value_490
        value_492 = local_t2p_l78_74f2c69a00_490
        value_493 = local_t2p_l76_7abea40ec6_481
        value_494 = local_t2p_l77_93acd82ba8_486
        value_495 = "$ZodCheckUpperCase"
        value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_495,))
        value_497 = _Cell(value_496)
        def value_498():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_0b66799513(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_498()
            return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_0b66799513, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_0b66799513), (state, ))
        value_499 = value_498()
        value_500 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    def.pattern ?? (def.pattern = regexes.uppercase);\n    $ZodCheckStringFormat.init(inst, def);\n}", False, True, value_499, True)
        value_501 = _Cell(value_500)
        value_502 = _Vector([value_497, value_501], 2)
        local_t2p_l79_e582939d8a_502 = _Cell(value_502)
        value_504 = local_t2p_l79_e582939d8a_502
        value_505 = value_504
        value_506 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_492, value_493, value_494, value_505, True)
        value_507 = value_506
        value_508 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_479, value_507, True)
        value_509 = state.global____npm_cache_packages_e149b34141797f1bdf_2632da7b75
        value_509 = value_509._value if not value_509._state else value_509.get()
        value_510 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_510 = value_510._value if not value_510._state else value_510.get()
        value_511 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_510, True)
        local_t2p_l80_57d75c6e32_511 = value_511
        value_513 = local_t2p_l80_57d75c6e32_511
        value_514 = "$constructor"
        value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
        value_516 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_513, value_515, True)
        local_t2p_l81_ac80d6242e_516 = value_516
        value_518 = local_t2p_l80_57d75c6e32_511
        value_519 = local_t2p_l81_ac80d6242e_516
        value_520 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_518, value_519, True)
        local_t2p_l82_620cd159b2_520 = value_520
        value_522 = local_t2p_l82_620cd159b2_520
        value_523 = local_t2p_l80_57d75c6e32_511
        value_524 = local_t2p_l81_ac80d6242e_516
        value_525 = "$ZodCheckIncludes"
        value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_525,))
        value_527 = _Cell(value_526)
        def value_528():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_6c9a1b401a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_528()
            return _Function(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_6c9a1b401a, invoke, clone, state._function_code(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_6c9a1b401a), (state, ))
        value_529 = value_528()
        value_530 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const escapedRegex = util.escapeRegex(def.includes);\n    // `String.prototype.includes(sub, position)` matches `sub` at `position`\n    // OR LATER, so the pattern must allow at least `position` leading chars\n    // (`{N,}`), not exactly `position` chars (`{N}`).\n    const pattern = new RegExp(typeof def.position === \"number\" ? `^.{${def.position},}${escapedRegex}` : escapedRegex);\n    def.pattern = pattern;\n    inst._zod.check = (payload) => {\n        if (payload.value.includes(def.includes, def.position))\n            return;\n        payload.issues.push({\n            origin: \"string\",\n            code: \"invalid_format\",\n            format: \"includes\",\n            includes: def.includes,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_529, True)
        value_531 = _Cell(value_530)
        value_532 = _Vector([value_527, value_531], 2)
        local_t2p_l83_8862fa430a_532 = _Cell(value_532)
        value_534 = local_t2p_l83_8862fa430a_532
        value_535 = value_534
        value_536 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_522, value_523, value_524, value_535, True)
        value_537 = value_536
        value_538 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_509, value_537, True)
        value_539 = state.global____npm_cache_packages_e149b34141797f1bdf_7ff25f9d19
        value_539 = value_539._value if not value_539._state else value_539.get()
        value_540 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_540 = value_540._value if not value_540._state else value_540.get()
        value_541 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_540, True)
        local_t2p_l84_b80febd6a6_541 = value_541
        value_543 = local_t2p_l84_b80febd6a6_541
        value_544 = "$constructor"
        value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_544,))
        value_546 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_543, value_545, True)
        local_t2p_l85_d19e62c43f_546 = value_546
        value_548 = local_t2p_l84_b80febd6a6_541
        value_549 = local_t2p_l85_d19e62c43f_546
        value_550 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_548, value_549, True)
        local_t2p_l86_e42fdd540d_550 = value_550
        value_552 = local_t2p_l86_e42fdd540d_550
        value_553 = local_t2p_l84_b80febd6a6_541
        value_554 = local_t2p_l85_d19e62c43f_546
        value_555 = "$ZodCheckStartsWith"
        value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_555,))
        value_557 = _Cell(value_556)
        def value_558():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_558()
            return _Function(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f, invoke, clone, state._function_code(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f), (state, ))
        value_559 = value_558()
        value_560 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const pattern = new RegExp(`^${util.escapeRegex(def.prefix)}.*`);\n    def.pattern ?? (def.pattern = pattern);\n    inst._zod.check = (payload) => {\n        if (payload.value.startsWith(def.prefix))\n            return;\n        payload.issues.push({\n            origin: \"string\",\n            code: \"invalid_format\",\n            format: \"starts_with\",\n            prefix: def.prefix,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_559, True)
        value_561 = _Cell(value_560)
        value_562 = _Vector([value_557, value_561], 2)
        local_t2p_l87_b8501ed3b0_562 = _Cell(value_562)
        value_564 = local_t2p_l87_b8501ed3b0_562
        value_565 = value_564
        value_566 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_552, value_553, value_554, value_565, True)
        value_567 = value_566
        value_568 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_539, value_567, True)
        value_569 = state.global____npm_cache_packages_e149b34141797f1bdf_1c72db3c2f
        value_569 = value_569._value if not value_569._state else value_569.get()
        value_570 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_570 = value_570._value if not value_570._state else value_570.get()
        value_571 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_570, True)
        local_t2p_l88_53a4f681e3_571 = value_571
        value_573 = local_t2p_l88_53a4f681e3_571
        value_574 = "$constructor"
        value_575 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_574,))
        value_576 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_573, value_575, True)
        local_t2p_l89_8ab40717a2_576 = value_576
        value_578 = local_t2p_l88_53a4f681e3_571
        value_579 = local_t2p_l89_8ab40717a2_576
        value_580 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_578, value_579, True)
        local_t2p_l90_7eadb0def4_580 = value_580
        value_582 = local_t2p_l90_7eadb0def4_580
        value_583 = local_t2p_l88_53a4f681e3_571
        value_584 = local_t2p_l89_8ab40717a2_576
        value_585 = "$ZodCheckEndsWith"
        value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_585,))
        value_587 = _Cell(value_586)
        def value_588():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_5af5d82508(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_588()
            return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_5af5d82508, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_5af5d82508), (state, ))
        value_589 = value_588()
        value_590 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const pattern = new RegExp(`.*${util.escapeRegex(def.suffix)}$`);\n    def.pattern ?? (def.pattern = pattern);\n    inst._zod.check = (payload) => {\n        if (payload.value.endsWith(def.suffix))\n            return;\n        payload.issues.push({\n            origin: \"string\",\n            code: \"invalid_format\",\n            format: \"ends_with\",\n            suffix: def.suffix,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_589, True)
        value_591 = _Cell(value_590)
        value_592 = _Vector([value_587, value_591], 2)
        local_t2p_l91_73f9084c56_592 = _Cell(value_592)
        value_594 = local_t2p_l91_73f9084c56_592
        value_595 = value_594
        value_596 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_582, value_583, value_584, value_595, True)
        value_597 = value_596
        value_598 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_569, value_597, True)
        value_599 = state.global____npm_cache_packages_e149b34141797f1bdf_51d7f1fa2f
        value_599 = value_599._value if not value_599._state else value_599.get()
        value_600 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_600 = value_600._value if not value_600._state else value_600.get()
        value_601 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_600, True)
        local_t2p_l92_887e886a3b_601 = value_601
        value_603 = local_t2p_l92_887e886a3b_601
        value_604 = "$constructor"
        value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_604,))
        value_606 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_603, value_605, True)
        local_t2p_l93_bae8f70828_606 = value_606
        value_608 = local_t2p_l92_887e886a3b_601
        value_609 = local_t2p_l93_bae8f70828_606
        value_610 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_608, value_609, True)
        local_t2p_l94_457d2acd90_610 = value_610
        value_612 = local_t2p_l94_457d2acd90_610
        value_613 = local_t2p_l92_887e886a3b_601
        value_614 = local_t2p_l93_bae8f70828_606
        value_615 = "$ZodCheckProperty"
        value_616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_615,))
        value_617 = _Cell(value_616)
        def value_618():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_dd14691245(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_618()
            return _Function(unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_dd14691245, invoke, clone, state._function_code(unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_dd14691245), (state, ))
        value_619 = value_618()
        value_620 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    inst._zod.check = (payload) => {\n        const result = def.schema._zod.run({\n            value: payload.value[def.property],\n            issues: [],\n        }, {});\n        if (result instanceof Promise) {\n            return result.then((result) => handleCheckPropertyResult(result, payload, def.property));\n        }\n        handleCheckPropertyResult(result, payload, def.property);\n        return;\n    };\n}", False, True, value_619, True)
        value_621 = _Cell(value_620)
        value_622 = _Vector([value_617, value_621], 2)
        local_t2p_l95_83189293b8_622 = _Cell(value_622)
        value_624 = local_t2p_l95_83189293b8_622
        value_625 = value_624
        value_626 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_612, value_613, value_614, value_625, True)
        value_627 = value_626
        value_628 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_599, value_627, True)
        value_629 = state.global____npm_cache_packages_e149b34141797f1bdf_65c4dc2d87
        value_629 = value_629._value if not value_629._state else value_629.get()
        value_630 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_630 = value_630._value if not value_630._state else value_630.get()
        value_631 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_630, True)
        local_t2p_l96_15cb31a92e_631 = value_631
        value_633 = local_t2p_l96_15cb31a92e_631
        value_634 = "$constructor"
        value_635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_634,))
        value_636 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_633, value_635, True)
        local_t2p_l97_710aa6b62f_636 = value_636
        value_638 = local_t2p_l96_15cb31a92e_631
        value_639 = local_t2p_l97_710aa6b62f_636
        value_640 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_638, value_639, True)
        local_t2p_l98_fb80d8a83a_640 = value_640
        value_642 = local_t2p_l98_fb80d8a83a_640
        value_643 = local_t2p_l96_15cb31a92e_631
        value_644 = local_t2p_l97_710aa6b62f_636
        value_645 = "$ZodCheckProperties"
        value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_645,))
        value_647 = _Cell(value_646)
        def value_648():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_44e509802e36.fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_648()
            return _Function(unit_44e509802e36.fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889, invoke, clone, state._function_code(unit_44e509802e36.fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889), (state, ))
        value_649 = value_648()
        value_650 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    util.hide(inst, Symbol.iterator, function* () {\n        yield inst;\n    });\n    // key and schema snapshotted together: reading one live and the other cached lets a later mutation of the caller's shape object pair a stale key with a missing schema\n    let entries;\n    inst._zod.check = (payload) => {\n        // the base schema already typed the value, so only a nullish one is rejected here: the properties read on a primitive too, matching z.property() on a string's length\n        if (payload.value == null) {\n            payload.issues.push({ expected: \"object\", code: \"invalid_type\", input: payload.value, inst });\n            return undefined;\n        }\n        entries ?? (entries = Reflect.ownKeys(def.shape).map((key) => [key, def.shape[key]]));\n        const input = payload.value;\n        let proms;\n        for (const [key, schema] of entries) {\n            const result = schema._zod.run({ value: input[key], issues: [] }, {});\n            if (result instanceof Promise) {\n                proms ?? (proms = []);\n                proms.push(result.then((result) => handleCheckPropertyResult(result, payload, key)));\n            }\n            else {\n                handleCheckPropertyResult(result, payload, key);\n            }\n        }\n        if (proms)\n            return Promise.all(proms).then(() => undefined);\n        return undefined;\n    };\n}", False, True, value_649, True)
        value_651 = _Cell(value_650)
        value_652 = _Vector([value_647, value_651], 2)
        local_t2p_l99_92f082e013_652 = _Cell(value_652)
        value_654 = local_t2p_l99_92f082e013_652
        value_655 = value_654
        value_656 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_642, value_643, value_644, value_655, True)
        value_657 = value_656
        value_658 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_629, value_657, True)
        value_659 = state.global____npm_cache_packages_e149b34141797f1bdf_ee60e8a6bc
        value_659 = value_659._value if not value_659._state else value_659.get()
        value_660 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_660 = value_660._value if not value_660._state else value_660.get()
        value_661 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_660, True)
        local_t2p_l100_b145b592de_661 = value_661
        value_663 = local_t2p_l100_b145b592de_661
        value_664 = "$constructor"
        value_665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_664,))
        value_666 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_663, value_665, True)
        local_t2p_l101_11840e347f_666 = value_666
        value_668 = local_t2p_l100_b145b592de_661
        value_669 = local_t2p_l101_11840e347f_666
        value_670 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_668, value_669, True)
        local_t2p_l102_cfdbf1cea5_670 = value_670
        value_672 = local_t2p_l102_cfdbf1cea5_670
        value_673 = local_t2p_l100_b145b592de_661
        value_674 = local_t2p_l101_11840e347f_666
        value_675 = "$ZodCheckMimeType"
        value_676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_675,))
        value_677 = _Cell(value_676)
        def value_678():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_678()
            return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88), (state, ))
        value_679 = value_678()
        value_680 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const mimeSet = new Set(def.mime);\n    inst._zod.check = (payload) => {\n        if (mimeSet.has(payload.value.type))\n            return;\n        payload.issues.push({\n            code: \"invalid_value\",\n            values: def.mime,\n            input: payload.value.type,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}", False, True, value_679, True)
        value_681 = _Cell(value_680)
        value_682 = _Vector([value_677, value_681], 2)
        local_t2p_l103_c6600a5705_682 = _Cell(value_682)
        value_684 = local_t2p_l103_c6600a5705_682
        value_685 = value_684
        value_686 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_672, value_673, value_674, value_685, True)
        value_687 = value_686
        value_688 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_659, value_687, True)
        value_689 = state.global____npm_cache_packages_e149b34141797f1bdf_026d46d150
        value_689 = value_689._value if not value_689._state else value_689.get()
        value_690 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_690 = value_690._value if not value_690._state else value_690.get()
        value_691 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_690, True)
        local_t2p_l104_7e36effbcb_691 = value_691
        value_693 = local_t2p_l104_7e36effbcb_691
        value_694 = "$constructor"
        value_695 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_694,))
        value_696 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_693, value_695, True)
        local_t2p_l105_94afa48e74_696 = value_696
        value_698 = local_t2p_l104_7e36effbcb_691
        value_699 = local_t2p_l105_94afa48e74_696
        value_700 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_698, value_699, True)
        local_t2p_l106_ce297db04e_700 = value_700
        value_702 = local_t2p_l106_ce297db04e_700
        value_703 = local_t2p_l104_7e36effbcb_691
        value_704 = local_t2p_l105_94afa48e74_696
        value_705 = "$ZodCheckOverwrite"
        value_706 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_705,))
        value_707 = _Cell(value_706)
        def value_708():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_708()
            return _Function(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0, invoke, clone, state._function_code(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0), (state, ))
        value_709 = value_708()
        value_710 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(inst, def) => {\n    $ZodCheck.init(inst, def);\n    inst._zod.check = (payload) => {\n        payload.value = def.tx(payload.value);\n    };\n}", False, True, value_709, True)
        value_711 = _Cell(value_710)
        value_712 = _Vector([value_707, value_711], 2)
        local_t2p_l107_4e12ac27c8_712 = _Cell(value_712)
        value_714 = local_t2p_l107_4e12ac27c8_712
        value_715 = value_714
        value_716 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_702, value_703, value_704, value_715, True)
        value_717 = value_716
        value_718 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_689, value_717, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6"
    if not _by_value:
        local_t2p_l131_8161343142_0 = local_t2p_l131_8161343142_0._value if not local_t2p_l131_8161343142_0._state else local_t2p_l131_8161343142_0.get()
        local_t2p_l132_5f21fb8a24_1 = local_t2p_l132_5f21fb8a24_1._value if not local_t2p_l132_5f21fb8a24_1._state else local_t2p_l132_5f21fb8a24_1.get()
        local_t2p_l134_a802cd0be7_3 = local_t2p_l134_a802cd0be7_3._value if not local_t2p_l134_a802cd0be7_3._state else local_t2p_l134_a802cd0be7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6, unit_51fda80c043a, unit_a92caf34bf34
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_8 as unit_a92caf34bf34
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6 = True
    try:
        value_5 = local_t2p_l134_a802cd0be7_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l131_8161343142_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l132_5f21fb8a24_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l134_a802cd0be7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l134_a802cd0be7_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_a92caf34bf34.fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a(state, local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2, local_t2p_l224_cf6aece5de_3, local_t2p_l225_a8efe57cb0_4, local_t2p_l226_6c9e9c148d_5, local_t2p_l227_2d4d13c241_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a"
    if not _by_value:
        local_t2p_l221_d6c300ab65_0 = local_t2p_l221_d6c300ab65_0._value if not local_t2p_l221_d6c300ab65_0._state else local_t2p_l221_d6c300ab65_0.get()
        local_t2p_l222_6f0d581dde_1 = local_t2p_l222_6f0d581dde_1._value if not local_t2p_l222_6f0d581dde_1._state else local_t2p_l222_6f0d581dde_1.get()
        local_t2p_l223_5ab93ccfa9_2 = local_t2p_l223_5ab93ccfa9_2._value if not local_t2p_l223_5ab93ccfa9_2._state else local_t2p_l223_5ab93ccfa9_2.get()
        local_t2p_l224_cf6aece5de_3 = local_t2p_l224_cf6aece5de_3._value if not local_t2p_l224_cf6aece5de_3._state else local_t2p_l224_cf6aece5de_3.get()
        local_t2p_l225_a8efe57cb0_4 = local_t2p_l225_a8efe57cb0_4._value if not local_t2p_l225_a8efe57cb0_4._state else local_t2p_l225_a8efe57cb0_4.get()
        local_t2p_l227_2d4d13c241_6 = local_t2p_l227_2d4d13c241_6._value if not local_t2p_l227_2d4d13c241_6._state else local_t2p_l227_2d4d13c241_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a, unit_3b63b15b2615, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a = True
    try:
        value_8 = local_t2p_l221_d6c300ab65_0
        value_9 = local_t2p_l222_6f0d581dde_1
        value_10 = local_t2p_l223_5ab93ccfa9_2
        value_11 = local_t2p_l227_2d4d13c241_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l224_cf6aece5de_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l225_a8efe57cb0_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l227_2d4d13c241_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_1f2a8b6f3e(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb = False
def fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, local_t2p_l402_f15f260e94_4, local_t2p_l403_6b35d8057f_5, local_t2p_l404_5f22ac6c13_6, local_t2p_l405_1e5446f27f_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb"
    if not _by_value:
        local_t2p_l398_6356d2a8f4_0 = local_t2p_l398_6356d2a8f4_0._value if not local_t2p_l398_6356d2a8f4_0._state else local_t2p_l398_6356d2a8f4_0.get()
        local_t2p_l399_3667e9a70a_1 = local_t2p_l399_3667e9a70a_1._value if not local_t2p_l399_3667e9a70a_1._state else local_t2p_l399_3667e9a70a_1.get()
        local_t2p_l400_502dc902b0_2 = local_t2p_l400_502dc902b0_2._value if not local_t2p_l400_502dc902b0_2._state else local_t2p_l400_502dc902b0_2.get()
        local_t2p_l401_708029a851_3 = local_t2p_l401_708029a851_3._value if not local_t2p_l401_708029a851_3._state else local_t2p_l401_708029a851_3.get()
        local_t2p_l402_f15f260e94_4 = local_t2p_l402_f15f260e94_4._value if not local_t2p_l402_f15f260e94_4._state else local_t2p_l402_f15f260e94_4.get()
        local_t2p_l403_6b35d8057f_5 = local_t2p_l403_6b35d8057f_5._value if not local_t2p_l403_6b35d8057f_5._state else local_t2p_l403_6b35d8057f_5.get()
        local_t2p_l405_1e5446f27f_7 = local_t2p_l405_1e5446f27f_7._value if not local_t2p_l405_1e5446f27f_7._state else local_t2p_l405_1e5446f27f_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb, unit_51fda80c043a, unit_fe3700ffc78b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_9 as unit_fe3700ffc78b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb = True
    try:
        value_9 = local_t2p_l398_6356d2a8f4_0
        value_10 = local_t2p_l399_3667e9a70a_1
        value_11 = local_t2p_l400_502dc902b0_2
        value_12 = local_t2p_l401_708029a851_3
        value_13 = local_t2p_l405_1e5446f27f_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l402_f15f260e94_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l403_6b35d8057f_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l405_1e5446f27f_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_dc9f9fa7d1(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba(state, local_t2p_l474_1c07885d0b_0, local_t2p_l475_7e914a0058_1, local_t2p_l476_ffeb3cef7b_2, local_t2p_l477_c38470c0d3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba"
    if not _by_value:
        local_t2p_l474_1c07885d0b_0 = local_t2p_l474_1c07885d0b_0._value if not local_t2p_l474_1c07885d0b_0._state else local_t2p_l474_1c07885d0b_0.get()
        local_t2p_l475_7e914a0058_1 = local_t2p_l475_7e914a0058_1._value if not local_t2p_l475_7e914a0058_1._state else local_t2p_l475_7e914a0058_1.get()
        local_t2p_l477_c38470c0d3_3 = local_t2p_l477_c38470c0d3_3._value if not local_t2p_l477_c38470c0d3_3._state else local_t2p_l477_c38470c0d3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba, unit_51fda80c043a, unit_ac97b36f10d7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba = True
    try:
        value_5 = local_t2p_l477_c38470c0d3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l474_1c07885d0b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l475_7e914a0058_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l477_c38470c0d3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l477_c38470c0d3_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_eab18a265e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0(state, local_t2p_l653_07b27e793e_0, local_t2p_l654_678a640f03_1, local_t2p_l655_353af15445_2, local_t2p_l656_cd98ff9fb5_3, local_t2p_l657_7d4f4a1a81_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0"
    if not _by_value:
        local_t2p_l656_cd98ff9fb5_3 = local_t2p_l656_cd98ff9fb5_3._value if not local_t2p_l656_cd98ff9fb5_3._state else local_t2p_l656_cd98ff9fb5_3.get()
        local_t2p_l657_7d4f4a1a81_4 = local_t2p_l657_7d4f4a1a81_4._value if not local_t2p_l657_7d4f4a1a81_4._state else local_t2p_l657_7d4f4a1a81_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac97b36f10d7, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l658_63d3135f75_6 = value_6
        value_8 = local_t2p_l658_63d3135f75_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "$ZodCheck", True)
        local_t2p_l659_baca5b472a_12 = value_12
        value_14 = local_t2p_l659_baca5b472a_12
        value_15 = "init"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l660_4f8a1c8e3f_17 = value_17
        value_19 = local_t2p_l659_baca5b472a_12
        value_20 = local_t2p_l660_4f8a1c8e3f_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l661_e945fede9b_21 = value_21
        value_23 = local_t2p_l661_e945fede9b_21
        value_24 = local_t2p_l659_baca5b472a_12
        value_25 = local_t2p_l660_4f8a1c8e3f_17
        value_26 = local_t2p_l656_cd98ff9fb5_3
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l657_7d4f4a1a81_4
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_27, value_29], 2)
        local_t2p_l662_a458eb8ed8_30 = _Cell(value_30)
        value_32 = local_t2p_l662_a458eb8ed8_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_33, True)
        value_35 = value_34
        value_36 = local_t2p_l656_cd98ff9fb5_3
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "_zod", True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "def", True)
        local_t2p_l663_97fcd78a94_38 = value_38
        value_40 = local_t2p_l658_63d3135f75_6
        value_41 = local_t2p_l663_97fcd78a94_38
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_40, value_41, True)
        value_43 = local_t2p_l663_97fcd78a94_38
        value_44 = value_43
        value_45 = value_44
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "when", True)
        local_t2p_l664_0e5f0726fa_46 = value_46
        value_48 = local_t2p_l664_0e5f0726fa_46
        value_49 = value_48.tag
        value_50 = value_49 == 0
        value_51 = value_50
        if not value_50:
            value_52 = local_t2p_l664_0e5f0726fa_46
            value_53 = value_52.tag
            value_54 = value_53 == 1
            value_51 = value_54
        if value_51:
            value_56 = local_t2p_l658_63d3135f75_6
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            local_t2p_l665_f03452befc_57 = value_57
            value_59 = "when"
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            local_t2p_l666_e16dd55cc3_60 = value_60
            value_62 = state.global____npm_cache_packages_e149b34141797f1bdf_96892c0266
            value_62 = value_62._value if not value_62._state else value_62.get()
            value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, "_whenHasLength", True)
            local_t2p_l667_78a377b956_63 = value_63
            value_65 = local_t2p_l665_f03452befc_57
            value_66 = local_t2p_l666_e16dd55cc3_60
            value_67 = local_t2p_l667_78a377b956_63
            value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_65, value_66, value_67, True, True)
            value_69 = local_t2p_l667_78a377b956_63
            value_70 = value_69
            value_71 = value_70
            value_55 = value_71
        else:
            value_72 = local_t2p_l664_0e5f0726fa_46
            value_55 = value_72
        value_73 = value_55
        value_74 = local_t2p_l656_cd98ff9fb5_3
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "_zod", True)
        local_t2p_l668_105b601752_75 = value_75
        value_77 = "check"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        local_t2p_l669_b5eb9cb06d_78 = value_78
        value_80 = local_t2p_l656_cd98ff9fb5_3
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l657_7d4f4a1a81_4
        value_83 = _Cell(value_82)
        def value_84(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_d39dabd039(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                value_87 = _Cell(value_86)
                value_88 = capture1._value if not capture1._state else capture1.get()
                value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                value_90 = _Cell(value_89)
                return value_84(value_87, value_90)
            return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_d39dabd039, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_d39dabd039), (state, capture0, capture1,))
        value_91 = value_84(value_81, value_83)
        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        const input = payload.value;\n        const units = input.length;\n        // A code point is one or two UTF-16 units, so fewer units than the floor can never reach it and twice the floor always clears it. Only in between is the exact count in doubt.\n        const length = typeof input === \"string\" && units >= def.minimum && units < def.minimum * 2\n            ? util.codePointLength(input)\n            : units;\n        if (length >= def.minimum)\n            return;\n        const origin = util.getLengthableOrigin(input);\n        payload.issues.push({\n            origin,\n            code: \"too_small\",\n            minimum: def.minimum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    }", False, True, value_91, True)
        local_t2p_l670_82db0306ec_92 = value_92
        value_94 = local_t2p_l668_105b601752_75
        value_95 = local_t2p_l669_b5eb9cb06d_78
        value_96 = local_t2p_l670_82db0306ec_92
        value_97 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_94, value_95, value_96, True, True)
        value_98 = local_t2p_l670_82db0306ec_92
        value_99 = value_98
        value_100 = value_99
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_101
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f(state, local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, local_t2p_l887_cde8f3ad78_2, local_t2p_l888_2e85d73c00_3, local_t2p_l889_49782b2e23_4, local_t2p_l890_81eec5714b_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f"
    if not _by_value:
        local_t2p_l885_4a798794b6_0 = local_t2p_l885_4a798794b6_0._value if not local_t2p_l885_4a798794b6_0._state else local_t2p_l885_4a798794b6_0.get()
        local_t2p_l886_1e2d09f06c_1 = local_t2p_l886_1e2d09f06c_1._value if not local_t2p_l886_1e2d09f06c_1._state else local_t2p_l886_1e2d09f06c_1.get()
        local_t2p_l887_cde8f3ad78_2 = local_t2p_l887_cde8f3ad78_2._value if not local_t2p_l887_cde8f3ad78_2._state else local_t2p_l887_cde8f3ad78_2.get()
        local_t2p_l888_2e85d73c00_3 = local_t2p_l888_2e85d73c00_3._value if not local_t2p_l888_2e85d73c00_3._state else local_t2p_l888_2e85d73c00_3.get()
        local_t2p_l890_81eec5714b_5 = local_t2p_l890_81eec5714b_5._value if not local_t2p_l890_81eec5714b_5._state else local_t2p_l890_81eec5714b_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f, unit_51fda80c043a, unit_ac97b36f10d7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f = True
    try:
        value_7 = local_t2p_l885_4a798794b6_0
        value_8 = local_t2p_l886_1e2d09f06c_1
        value_9 = local_t2p_l890_81eec5714b_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l887_cde8f3ad78_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l888_2e85d73c00_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l890_81eec5714b_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_261ff63531(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35(state, local_t2p_l1073_d3f4cd62d8_0, local_t2p_l1074_a84142884e_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35"
    if not _by_value:
        local_t2p_l1073_d3f4cd62d8_0 = local_t2p_l1073_d3f4cd62d8_0._value if not local_t2p_l1073_d3f4cd62d8_0._state else local_t2p_l1073_d3f4cd62d8_0.get()
        local_t2p_l1074_a84142884e_1 = local_t2p_l1074_a84142884e_1._value if not local_t2p_l1074_a84142884e_1._state else local_t2p_l1074_a84142884e_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35, unit_700acde97527, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_a as unit_700acde97527
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35 = True
    try:
        value_3 = local_t2p_l1074_a84142884e_1
        value_4 = local_t2p_l1073_d3f4cd62d8_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_700acde97527.fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _storage._copy_e18b50ad06c684(value_7, True)
                value_9 = _Cell(value_8)
                return value_6(value_9)
            return _Function(unit_700acde97527.fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3, invoke, clone, state._function_code(unit_700acde97527.fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3), (state, capture0,))
        value_10 = value_6(value_5)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d07f18a2d0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_30d38e177b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ee60e8a6bc
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_026d46d150
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_60570ba400 = False
def fn____npm_cache_packages_e149b34141797f1bdf_60570ba400(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_60570ba400"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_60570ba400, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_60570ba400:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_60570ba400 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckLengthEquals", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b568190735 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b568190735(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b568190735"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b568190735, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b568190735:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b568190735 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckProperties", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
