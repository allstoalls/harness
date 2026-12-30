# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_creat_38af82cd9d = False
def fn_packages_client_store_lib_index_js_creat_38af82cd9d(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_creat_38af82cd9d"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_3 = local_t2p_l109_9cb708f1bd_3._value if not local_t2p_l109_9cb708f1bd_3._state else local_t2p_l109_9cb708f1bd_3.get()
        local_t2p_l110_ea352cdc7a_4 = local_t2p_l110_ea352cdc7a_4._value if not local_t2p_l110_ea352cdc7a_4._state else local_t2p_l110_ea352cdc7a_4.get()
    global _linked_fn_packages_client_store_lib_index_js_creat_38af82cd9d, unit_1e37e264b315, unit_232313f05355, unit_42c03ace01dc, unit_51fda80c043a, unit_59687d4ca41b, unit_5f1acd6a945c, unit_5f3e1c5488dd, unit_73e301235121, unit_7b3fe7ddb961, unit_839268397f24, unit_870c0fcb16d1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_dd5ac2d3ca7d, unit_f6e44bf2cef1, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_creat_38af82cd9d:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_5 as unit_1e37e264b315
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm import vanilla_70ac10de88 as unit_42c03ace01dc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_0 as unit_59687d4ca41b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_a as unit_5f3e1c5488dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_6 as unit_839268397f24
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_b as unit_870c0fcb16d1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_3 as unit_dd5ac2d3ca7d
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_creat_38af82cd9d = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "withSelector", False, True)
        local_t2p_l111_90fcc95819_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "api", False, True)
        local_t2p_l112_d2555c70f0_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "subscribe", True, True)
        local_t2p_l113_2af19f2002_10 = value_10
        value_12 = local_t2p_l111_90fcc95819_6
        value_13 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_13, "subscribeWithSelector", "subscribeWithSelector", True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = local_t2p_l109_9cb708f1bd_3
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                return value_18(value_21)
            return _Function(unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644, invoke, clone, state._function_code(unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_c_d28ff7c644), (state, capture0,))
        value_22 = value_18(value_17)
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => init", False, True, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l114_c1b047f1d0_25 = _Cell(value_25)
        value_27 = local_t2p_l114_c1b047f1d0_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_28, "subscribeWithSelector", True, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_29, True)
        value_31 = local_t2p_l112_d2555c70f0_8
        value_32 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_32, "createStore", "createStore", True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = _Vector([], 0)
        local_t2p_l115_7d3eede67d_35 = _Cell(value_35)
        value_37 = local_t2p_l115_7d3eede67d_35
        value_38 = value_37
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_38, "createStore", True, True)
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_41 = local_t2p_l111_90fcc95819_6
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l116_1b5eaeac14_44 = _Cell(value_44)
        value_46 = local_t2p_l116_1b5eaeac14_44
        value_47 = value_46
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_47, "createStore(...)", True, True)
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_48, True)
        value_50 = local_t2p_l110_ea352cdc7a_4
        local_t2p_l117_eddef7ff3e_50 = value_50
        value_52 = local_t2p_l117_eddef7ff3e_50
        value_53 = value_52.tag
        value_54 = value_53 == 0
        value_55 = value_54
        if not value_54:
            value_56 = local_t2p_l117_eddef7ff3e_50
            value_57 = value_56.tag
            value_58 = value_57 == 1
            value_55 = value_58
        if value_55:
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_59 = value_60
        else:
            value_61 = local_t2p_l117_eddef7ff3e_50
            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "persist", True)
            value_59 = value_62
        value_63 = value_59
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            def value_65():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_b1dfbe135f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_65()
                return _Function(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_b1dfbe135f, invoke, clone, state._function_code(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_b1dfbe135f), (state, ))
            value_66 = value_65()
            value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:4910", "attachPersistence", 2.0, "function attachPersistence(api, name) {\n\tif (typeof localStorage === \"undefined\") return;\n\ttry {\n\t\tconst raw = localStorage.getItem(name);\n\t\tif (raw !== null) api.setState(devFreeze(JSON.parse(raw)), true);\n\t} catch (error) {\n\t\tconsole.error(`snapshot store '${name}' rehydration failed:`, error);\n\t}\n\tapi.subscribe((state) => {\n\t\ttry {\n\t\t\tlocalStorage.setItem(name, JSON.stringify(state));\n\t\t} catch (error) {\n\t\t\tconsole.error(`snapshot store '${name}' persistence failed:`, error);\n\t\t}\n\t});\n}", True, True, value_66, True)
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_69 = local_t2p_l112_d2555c70f0_8
            value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
            value_71 = _Cell(value_70)
            value_72 = local_t2p_l110_ea352cdc7a_4
            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "persist", True)
            value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "name", True)
            value_75 = _Cell(value_74)
            value_76 = _Vector([value_71, value_75], 2)
            local_t2p_l118_0f6ac37989_76 = _Cell(value_76)
            value_78 = local_t2p_l118_0f6ac37989_76
            value_79 = value_78
            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_67, value_68, value_79, "attachPersistence", True, True)
        else:
            pass
        value_81 = local_t2p_l113_2af19f2002_10
        value_82 = local_t2p_l112_d2555c70f0_8
        value_83 = _Cell(value_82)
        def value_84(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_c_e6b7f6dca6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _Cell(value_85)
                return value_84(value_86)
            return _Function(unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_c_e6b7f6dca6, invoke, clone, state._function_code(unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_c_e6b7f6dca6), (state, capture0,))
        value_87 = value_84(value_83)
        value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "subscribe", 1.0, "(fn) => api.subscribe(() => {\n\t\tnotifySubscribers([fn], \"[client-store]\");\n\t})", False, True, value_87, True)
        value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_88, True)
        value_90 = local_t2p_l110_ea352cdc7a_4
        local_t2p_l119_ee62bc8e3f_90 = value_90
        value_92 = local_t2p_l119_ee62bc8e3f_90
        value_93 = value_92.tag
        value_94 = value_93 == 0
        value_95 = value_94
        if not value_94:
            value_96 = local_t2p_l119_ee62bc8e3f_90
            value_97 = value_96.tag
            value_98 = value_97 == 1
            value_95 = value_98
        if value_95:
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_99 = value_100
        else:
            value_101 = local_t2p_l119_ee62bc8e3f_90
            value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "flush", True)
            value_99 = value_102
        value_103 = value_99
        value_104 = "raf"
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_103, value_105, True)
        value_107 = value_106
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_107,))
        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_108, True)
        if value_109:
            value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "listeners", False, True)
            local_t2p_l120_83e9545801_110 = value_110
            value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "flush", False, True)
            local_t2p_l121_e79894b9e9_112 = value_112
            value_114 = local_t2p_l120_83e9545801_110
            value_115 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
            value_116 = _Vector([], 0)
            local_t2p_l122_6062ad4e09_116 = _Cell(value_116)
            value_118 = local_t2p_l122_6062ad4e09_116
            value_119 = value_118
            value_120 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_115, value_119, True)
            value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_114, value_120, True)
            value_122 = local_t2p_l121_e79894b9e9_112
            def value_123():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_c_7a316178f4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_123()
                return _Function(unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_c_7a316178f4, invoke, clone, state._function_code(unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_c_7a316178f4), (state, ))
            value_124 = value_123()
            value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:2688", "rafBatch", 1.0, "function rafBatch(notify) {\n\tconst schedule = typeof requestAnimationFrame === \"function\" ? (fn) => {\n\t\trequestAnimationFrame(() => {\n\t\t\tfn();\n\t\t});\n\t} : (fn) => {\n\t\tqueueMicrotask(fn);\n\t};\n\tlet scheduled = false;\n\treturn () => {\n\t\tif (scheduled) return;\n\t\tscheduled = true;\n\t\tschedule(() => {\n\t\t\tscheduled = false;\n\t\t\tnotify();\n\t\t});\n\t};\n}", True, True, value_124, True)
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_127 = local_t2p_l120_83e9545801_110
            value_128 = _Cell(value_127)
            def value_129(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_130 = capture0._value if not capture0._state else capture0.get()
                    value_131 = _Cell(value_130)
                    return value_129(value_131)
                return _Function(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc, invoke, clone, state._function_code(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc), (state, capture0,))
            value_132 = value_129(value_128)
            value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n\t\t\tnotifySubscribers(listeners, \"[client-store]\");\n\t\t}", False, True, value_132, True)
            value_134 = _Cell(value_133)
            value_135 = _Vector([value_134], 1)
            local_t2p_l123_b768544202_135 = _Cell(value_135)
            value_137 = local_t2p_l123_b768544202_135
            value_138 = value_137
            value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_125, value_126, value_138, "rafBatch", True, True)
            value_140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_122, value_139, True)
            value_141 = local_t2p_l112_d2555c70f0_8
            value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141, True)
            local_t2p_l124_90f030d837_142 = value_142
            value_144 = local_t2p_l124_90f030d837_142
            value_145 = "subscribe"
            value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
            value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_144, value_146, True)
            local_t2p_l125_dfc203f750_147 = value_147
            value_149 = local_t2p_l124_90f030d837_142
            value_150 = local_t2p_l125_dfc203f750_147
            value_151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_149, value_150, True)
            local_t2p_l126_a538c967b7_151 = value_151
            value_153 = local_t2p_l126_a538c967b7_151
            value_154 = local_t2p_l124_90f030d837_142
            value_155 = local_t2p_l125_dfc203f750_147
            value_156 = local_t2p_l121_e79894b9e9_112
            value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156, True)
            value_158 = _Cell(value_157)
            value_159 = _Vector([value_158], 1)
            local_t2p_l127_ca7e0756c7_159 = _Cell(value_159)
            value_161 = local_t2p_l127_ca7e0756c7_159
            value_162 = value_161
            value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_153, value_154, value_155, value_162, True)
            value_164 = value_163
            value_165 = local_t2p_l120_83e9545801_110
            value_166 = _Cell(value_165)
            def value_167(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_c_b05b857e67(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_168 = capture0._value if not capture0._state else capture0.get()
                    value_169 = _Cell(value_168)
                    return value_167(value_169)
                return _Function(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_c_b05b857e67, invoke, clone, state._function_code(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_c_b05b857e67), (state, capture0,))
            value_170 = value_167(value_166)
            value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "subscribe", 1.0, "(fn) => {\n\t\t\tlisteners.add(fn);\n\t\t\treturn () => {\n\t\t\t\tlisteners.delete(fn);\n\t\t\t};\n\t\t}", False, True, value_170, True)
            local_t2p_l128_3a025aedb1_171 = value_171
            value_173 = local_t2p_l113_2af19f2002_10
            value_174 = local_t2p_l128_3a025aedb1_171
            value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_173, value_174, True)
            value_176 = local_t2p_l128_3a025aedb1_171
            value_177 = value_176
            value_178 = value_177
        else:
            pass
        value_179 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l129_56603719a4_179 = value_179
        value_181 = local_t2p_l129_56603719a4_179
        value_182 = local_t2p_l112_d2555c70f0_8
        value_183 = _Cell(value_182)
        def value_184(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_c_52f3edef52(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_185 = capture0._value if not capture0._state else capture0.get()
                value_186 = _Cell(value_185)
                return value_184(value_186)
            return _Function(unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_c_52f3edef52, invoke, clone, state._function_code(unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_c_52f3edef52), (state, capture0,))
        value_187 = value_184(value_183)
        value_188 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getSnapshot", 0.0, "() => api.getState()", False, True, value_187, True)
        value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_181, "getSnapshot", value_188, True)
        value_190 = local_t2p_l129_56603719a4_179
        value_191 = local_t2p_l113_2af19f2002_10
        value_192 = _Cell(value_191)
        def value_193(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_03cf3f4cb0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_194 = capture0._value if not capture0._state else capture0.get()
                value_195 = _Cell(value_194)
                return value_193(value_195)
            return _Function(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_03cf3f4cb0, invoke, clone, state._function_code(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_03cf3f4cb0), (state, capture0,))
        value_196 = value_193(value_192)
        value_197 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "subscribe", 1.0, "(fn) => subscribe(fn)", False, True, value_196, True)
        value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_190, "subscribe", value_197, True)
        value_199 = local_t2p_l129_56603719a4_179
        value_200 = local_t2p_l112_d2555c70f0_8
        value_201 = _Cell(value_200)
        def value_202(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_203 = capture0._value if not capture0._state else capture0.get()
                value_204 = _Cell(value_203)
                return value_202(value_204)
            return _Function(unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c, invoke, clone, state._function_code(unit_839268397f24.fn_packages_client_store_lib_index_js_t2p_c_1a2d69fb7c), (state, capture0,))
        value_205 = value_202(value_201)
        value_206 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "update", 1.0, "(mutator) => {\n\t\t\tapi.setState(produce(api.getState(), (draft) => {\n\t\t\t\tmutator(draft);\n\t\t\t}), true);\n\t\t}", False, True, value_205, True)
        value_207 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_199, "update", value_206, True)
        value_208 = local_t2p_l129_56603719a4_179
        value_209 = local_t2p_l112_d2555c70f0_8
        value_210 = _Cell(value_209)
        def value_211(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_7c1a1be437(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_212 = capture0._value if not capture0._state else capture0.get()
                value_213 = _Cell(value_212)
                return value_211(value_213)
            return _Function(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_7c1a1be437, invoke, clone, state._function_code(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_7c1a1be437), (state, capture0,))
        value_214 = value_211(value_210)
        value_215 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 1.0, "(next) => {\n\t\t\tapi.setState(devFreeze(next), true);\n\t\t}", False, True, value_214, True)
        value_216 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_208, "set", value_215, True)
        value_217 = local_t2p_l129_56603719a4_179
        value_218 = value_217
        return value_218
        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_219
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21 = False
def fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21, unit_0512a5b21d7f, unit_150b0a3505e0, unit_49228ae20139, unit_5f1acd6a945c, unit_8503b917afb1, unit_fef7d2b06412
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_9 as unit_0512a5b21d7f
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_2 as unit_fef7d2b06412
        _linked_fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21 = True
    try:
        value_1 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_e_1531d91a1c(state)
            def clone():
                return value_2()
            return _Function(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_e_1531d91a1c, invoke, clone, state._function_code(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_e_1531d91a1c), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "createSnapshotStore", value_1, "createSnapshotStore_3584", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_e_11376950e2(state)
            def clone():
                return value_7()
            return _Function(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_e_11376950e2, invoke, clone, state._function_code(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_e_11376950e2), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "defineStore", value_6, "defineStore_6446", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_e_834b204a06(state)
            def clone():
                return value_12()
            return _Function(unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_e_834b204a06, invoke, clone, state._function_code(unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_e_834b204a06), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "notifySubscribers", value_11, "notifySubscribers_936", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_e_233505baba(state)
            def clone():
                return value_17()
            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_e_233505baba, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_e_233505baba), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "shallowEqual", value_16, "shallowEqual_1733", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_e_059369cee1(state)
            def clone():
                return value_22()
            return _Function(unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_e_059369cee1, invoke, clone, state._function_code(unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_e_059369cee1), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "__$dsh_client_module_manifest", value_21, "__$dsh_client_module_manifest_7435", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_5, value_10, value_15, value_20, value_25], 5)
        local_t2p_l169_cfb1510321_26 = _Cell(value_26)
        value_28 = local_t2p_l169_cfb1510321_26
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_26754e6dd8 = False
def fn_packages_client_store_lib_index_js_t2p_c_26754e6dd8(state, local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, local_t2p_l609_8eb6f84026_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_26754e6dd8"
    if not _by_value:
        local_t2p_l606_548bfca67e_0 = local_t2p_l606_548bfca67e_0._value if not local_t2p_l606_548bfca67e_0._state else local_t2p_l606_548bfca67e_0.get()
        local_t2p_l607_d1388aeabe_1 = local_t2p_l607_d1388aeabe_1._value if not local_t2p_l607_d1388aeabe_1._state else local_t2p_l607_d1388aeabe_1.get()
        local_t2p_l609_8eb6f84026_3 = local_t2p_l609_8eb6f84026_3._value if not local_t2p_l609_8eb6f84026_3._state else local_t2p_l609_8eb6f84026_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_26754e6dd8, unit_51fda80c043a, unit_fef7d2b06412
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_26754e6dd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_2 as unit_fef7d2b06412
        _linked_fn_packages_client_store_lib_index_js_t2p_c_26754e6dd8 = True
    try:
        value_5 = local_t2p_l609_8eb6f84026_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l606_548bfca67e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l607_d1388aeabe_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l609_8eb6f84026_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = _Cell(value_12)
        value_14 = unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8(state, value_6, value_8, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value
