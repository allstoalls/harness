# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_seed_ts_compiled_d067baf6de = False
def fn_packages_client_web_src_seed_ts_compiled_d067baf6de(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_seed_ts_compiled_d067baf6de"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn_packages_client_web_src_seed_ts_compiled_d067baf6de, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f0d83459cae0, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_seed_ts_compiled_d067baf6de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_seed_ts_compiled_d067baf6de = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "manifest", False, True)
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l6_67104717c4_6
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l7_cf2c831fd4_9 = value_9
        value_11 = local_t2p_l7_cf2c831fd4_9
        value_12 = "get"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l8_73d7c64049_14 = value_14
        value_16 = local_t2p_l7_cf2c831fd4_9
        value_17 = local_t2p_l8_73d7c64049_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l9_48b1474cb7_18 = value_18
        value_20 = local_t2p_l9_48b1474cb7_18
        value_21 = local_t2p_l7_cf2c831fd4_9
        value_22 = local_t2p_l8_73d7c64049_14
        value_23 = local_t2p_l5_b0cb50bf84_4
        value_24 = _Cell(value_23)
        value_25 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_25, "STATIC_MODULE_MANIFEST_EXPORT", "STATIC_MODULE_MANIFEST_EXPORT", True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_24, value_27], 2)
        local_t2p_l10_bfb1783f2d_28 = _Cell(value_28)
        value_30 = local_t2p_l10_bfb1783f2d_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_31, True)
        value_33 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_33, True)
        value_35 = local_t2p_l6_67104717c4_6
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_36, True)
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = "object"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_39, value_41, True)
        value_43 = not (value_42)
        value_44 = value_43
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
        local_t2p_l11_3de17e38ad_45 = _Cell(value_45)
        while True:
            value_47 = True
            if not value_47:
                break
            try:
                value_48 = local_t2p_l11_3de17e38ad_45._value if not local_t2p_l11_3de17e38ad_45._state else local_t2p_l11_3de17e38ad_45.get()
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
                value_50 = not (value_49)
                if value_50:
                    def value_51():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        value_52 = local_t2p_l6_67104717c4_6
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_53, value_54, True)
                        value_56 = value_55
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                        local_t2p_l11_3de17e38ad_45._value = value_57
                        local_t2p_l11_3de17e38ad_45._state = 0
                    value_51()
                else:
                    def value_58():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        raise _Break()
                    value_58()
                value_59 = local_t2p_l11_3de17e38ad_45._value if not local_t2p_l11_3de17e38ad_45._state else local_t2p_l11_3de17e38ad_45.get()
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
                value_61 = not (value_60)
                if value_61:
                    def value_62():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        value_63 = local_t2p_l6_67104717c4_6
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
                        value_65 = "id"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                        value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_64, value_66, True)
                        value_68 = value_67
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
                        value_71 = not (value_70)
                        value_72 = value_71
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                        local_t2p_l11_3de17e38ad_45._value = value_73
                        local_t2p_l11_3de17e38ad_45._state = 0
                    value_62()
                else:
                    def value_74():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        raise _Break()
                    value_74()
                value_75 = local_t2p_l11_3de17e38ad_45._value if not local_t2p_l11_3de17e38ad_45._state else local_t2p_l11_3de17e38ad_45.get()
                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75, True)
                value_77 = not (value_76)
                if value_77:
                    def value_78():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        value_79 = local_t2p_l6_67104717c4_6
                        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
                        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "id", True)
                        value_82 = local_t2p_l4_683efe3e44_3
                        value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_81, value_82, True)
                        value_84 = not (value_83)
                        value_85 = value_84
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_85,))
                        local_t2p_l11_3de17e38ad_45._value = value_86
                        local_t2p_l11_3de17e38ad_45._state = 0
                    value_78()
                else:
                    def value_87():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        raise _Break()
                    value_87()
                value_88 = local_t2p_l11_3de17e38ad_45._value if not local_t2p_l11_3de17e38ad_45._state else local_t2p_l11_3de17e38ad_45.get()
                value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
                value_90 = not (value_89)
                if value_90:
                    def value_91():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        value_92 = local_t2p_l6_67104717c4_6
                        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
                        value_94 = "factory"
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                        value_96 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_93, value_95, True)
                        value_97 = value_96
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_98, True)
                        value_100 = not (value_99)
                        value_101 = value_100
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                        local_t2p_l11_3de17e38ad_45._value = value_102
                        local_t2p_l11_3de17e38ad_45._state = 0
                    value_91()
                else:
                    def value_103():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        raise _Break()
                    value_103()
                value_104 = local_t2p_l11_3de17e38ad_45._value if not local_t2p_l11_3de17e38ad_45._state else local_t2p_l11_3de17e38ad_45.get()
                value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_104, True)
                value_106 = not (value_105)
                if value_106:
                    def value_107():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        value_108 = local_t2p_l6_67104717c4_6
                        value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
                        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "factory", True)
                        value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_110, True)
                        value_112 = value_111
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                        value_114 = "function"
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                        value_116 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_113, value_115, True)
                        value_117 = not (value_116)
                        value_118 = value_117
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
                        local_t2p_l11_3de17e38ad_45._value = value_119
                        local_t2p_l11_3de17e38ad_45._state = 0
                    value_107()
                else:
                    def value_120():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        raise _Break()
                    value_120()
                value_121 = local_t2p_l11_3de17e38ad_45._value if not local_t2p_l11_3de17e38ad_45._state else local_t2p_l11_3de17e38ad_45.get()
                value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_121, True)
                value_123 = not (value_122)
                if value_123:
                    def value_124():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        value_125 = local_t2p_l6_67104717c4_6
                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125, True)
                        value_127 = "meta"
                        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                        value_129 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_126, value_128, True)
                        value_130 = value_129
                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
                        local_t2p_l12_ce5cecb714_131 = _Cell(value_131)
                        while True:
                            value_133 = True
                            if not value_133:
                                break
                            try:
                                value_134 = local_t2p_l12_ce5cecb714_131._value if not local_t2p_l12_ce5cecb714_131._state else local_t2p_l12_ce5cecb714_131.get()
                                value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_134, True)
                                if value_135:
                                    value_136 = local_t2p_l6_67104717c4_6
                                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136, True)
                                    value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "meta", True)
                                    value_139 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                                    value_140 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_138, value_139, True)
                                    value_141 = not (value_140)
                                    value_142 = value_141
                                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                                    local_t2p_l12_ce5cecb714_131._value = value_143
                                    local_t2p_l12_ce5cecb714_131._state = 0
                                else:
                                    raise _Break()
                                value_144 = local_t2p_l12_ce5cecb714_131._value if not local_t2p_l12_ce5cecb714_131._state else local_t2p_l12_ce5cecb714_131.get()
                                value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_144, True)
                                if value_145:
                                    value_146 = local_t2p_l6_67104717c4_6
                                    value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
                                    value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_147, "meta", True)
                                    value_149 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_148, True)
                                    value_150 = value_149
                                    value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                                    value_152 = "function"
                                    value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                                    value_154 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_151, value_153, True)
                                    value_155 = not (value_154)
                                    value_156 = value_155
                                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                                    local_t2p_l12_ce5cecb714_131._value = value_157
                                    local_t2p_l12_ce5cecb714_131._state = 0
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
                        value_158 = local_t2p_l12_ce5cecb714_131._value if not local_t2p_l12_ce5cecb714_131._state else local_t2p_l12_ce5cecb714_131.get()
                        value_159 = value_158
                        local_t2p_l11_3de17e38ad_45._value = value_159
                        local_t2p_l11_3de17e38ad_45._state = 0
                    value_124()
                else:
                    def value_160():
                        nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4
                        raise _Break()
                    value_160()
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
        value_161 = local_t2p_l11_3de17e38ad_45._value if not local_t2p_l11_3de17e38ad_45._state else local_t2p_l11_3de17e38ad_45.get()
        value_162 = value_161
        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_162, True)
        if value_163:
            value_164 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_165 = "web boot: "
            value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
            value_167 = local_t2p_l4_683efe3e44_3
            value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_167, True)
            value_169 = " must be built with staticLinked before shell assembly"
            value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
            value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_168, value_170, True)
            value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_166, value_171, True)
            value_173 = _Cell(value_172)
            value_174 = _Vector([value_173], 1)
            local_t2p_l13_7c5e0b83ce_174 = _Cell(value_174)
            value_176 = local_t2p_l13_7c5e0b83ce_174
            value_177 = value_176
            value_178 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_164, value_177, True)
            raise _Thrown("_exception_e18b50ad06c684", value_178, True)
        else:
            pass
        value_179 = local_t2p_l6_67104717c4_6
        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179, True)
        raise _Return(value_180)
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_181)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_platform_5339db6f55 = False
def fn_packages_client_web_src_seed_ts_platform_5339db6f55(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_seed_ts_platform_5339db6f55"
    if not _by_value:
        local_t2p_l17_abcbcd630c_3 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        local_t2p_l18_8601e4b9fd_4 = local_t2p_l18_8601e4b9fd_4._value if not local_t2p_l18_8601e4b9fd_4._state else local_t2p_l18_8601e4b9fd_4.get()
    global _linked_fn_packages_client_web_src_seed_ts_platform_5339db6f55, unit_232313f05355, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_seed_ts_platform_5339db6f55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_seed_ts_platform_5339db6f55 = True
    try:
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l19_4c1a73dcb3_6 = value_6
        value_8 = local_t2p_l19_4c1a73dcb3_6
        value_9 = local_t2p_l17_abcbcd630c_3
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "id", value_9, True)
        value_11 = local_t2p_l19_4c1a73dcb3_6
        value_12 = local_t2p_l18_8601e4b9fd_4
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                return value_14(value_17)
            return _Function(fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c), (state, capture0,))
        value_18 = value_14(value_13)
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "factory", 0.0, "", False, True, value_18, True)
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_11, "factory", value_19, True)
        value_21 = local_t2p_l19_4c1a73dcb3_6
        value_22 = value_21
        return value_22
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_getStati_c45166fe23 = False
def fn_packages_client_web_src_seed_ts_getStati_c45166fe23(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2):
    "Generated function: fn_packages_client_web_src_seed_ts_getStati_c45166fe23"
    global _linked_fn_packages_client_web_src_seed_ts_getStati_c45166fe23, unit_150b0a3505e0, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_8897c54e0b55, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_seed_ts_getStati_c45166fe23:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_npm_zod.units import index_a07515f547 as unit_8897c54e0b55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_seed_ts_getStati_c45166fe23 = True
    try:
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l23_70c7383ef8_4 = value_4
        value_6 = local_t2p_l23_70c7383ef8_4
        value_7 = "values"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l24_80c640f929_9 = value_9
        value_11 = local_t2p_l23_70c7383ef8_4
        value_12 = local_t2p_l24_80c640f929_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l25_e68f9c066f_13 = value_13
        value_15 = local_t2p_l25_e68f9c066f_13
        value_16 = local_t2p_l23_70c7383ef8_4
        value_17 = local_t2p_l24_80c640f929_9
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l26_3953cfda15_18 = value_18
        value_20 = local_t2p_l26_3953cfda15_18
        def value_21():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_21()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13), (state, ))
        value_22 = value_21()
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_seed_ts:1076", "platform", 2.0, "", True, True, value_22, True)
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_25 = "@deepseek-ai/cordis"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = _Cell(value_26)
        value_28 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_28, True)
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_27, value_30], 2)
        local_t2p_l27_bbe1d21ecf_31 = _Cell(value_31)
        value_33 = local_t2p_l27_bbe1d21ecf_31
        value_34 = value_33
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_34, "platform", True, True)
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "@deepseek-ai/cordis", value_35, True)
        value_37 = local_t2p_l26_3953cfda15_18
        def value_38():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_38()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13), (state, ))
        value_39 = value_38()
        value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_seed_ts:1076", "platform", 2.0, "", True, True, value_39, True)
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_42 = "cordis"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = _Cell(value_43)
        value_45 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_45, True)
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_44, value_47], 2)
        local_t2p_l28_fa5f01525c_48 = _Cell(value_48)
        value_50 = local_t2p_l28_fa5f01525c_48
        value_51 = value_50
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_40, value_41, value_51, "platform", True, True)
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_37, "cordis", value_52, True)
        value_54 = local_t2p_l26_3953cfda15_18
        def value_55():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_55()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13), (state, ))
        value_56 = value_55()
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_seed_ts:1076", "platform", 2.0, "", True, True, value_56, True)
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_59 = "zod"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = _Cell(value_60)
        value_62 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4
        value_62 = value_62._value if not value_62._state else value_62.get()
        value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_62, True)
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_61, value_64], 2)
        local_t2p_l29_4c5d1997b2_65 = _Cell(value_65)
        value_67 = local_t2p_l29_4c5d1997b2_65
        value_68 = value_67
        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_57, value_58, value_68, "platform", True, True)
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_54, "zod", value_69, True)
        value_71 = local_t2p_l26_3953cfda15_18
        def value_72():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_72()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d), (state, ))
        value_73 = value_72()
        value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_seed_ts:487", "compiledModule", 2.0, "", True, True, value_73, True)
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_76 = "@deepseek-ai/dsh-client-store"
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
        value_78 = _Cell(value_77)
        value_79 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_79 = value_79._value if not value_79._state else value_79.get()
        value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_79, True)
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_78, value_81], 2)
        local_t2p_l30_f4b3324412_82 = _Cell(value_82)
        value_84 = local_t2p_l30_f4b3324412_82
        value_85 = value_84
        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_74, value_75, value_85, "compiledModule", True, True)
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_71, "@deepseek-ai/dsh-client-store", value_86, True)
        value_88 = local_t2p_l26_3953cfda15_18
        value_89 = value_88
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_90], 1)
        local_t2p_l31_c45a39a612_91 = _Cell(value_91)
        value_93 = local_t2p_l31_c45a39a612_91
        value_94 = value_93
        value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_94, True)
        value_96 = value_95
        return value_96
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_97
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97(state) -> None:
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba = False
def fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba, unit_150b0a3505e0, unit_8708833b1cd3, unit_8897c54e0b55, unit_f0d83459cae0
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_npm_zod.units import index_a07515f547 as unit_8897c54e0b55
        from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba = True
    try:
        value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_2, value_4, value_6, value_8], 4)
        local_t2p_l32_adacdc6612_9 = _Cell(value_9)
        value_11 = local_t2p_l32_adacdc6612_9
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b = False
def fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b(state) -> None:
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_b1eb9d3b1b = True
    try:
        value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_047a527543 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_047a527543(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_047a527543"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_047a527543, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_047a527543:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_047a527543 = True
    try:
        value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "getStaticModules", value_1, "getStaticModules_1741", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l33_2273933e52_6 = _Cell(value_6)
        value_8 = local_t2p_l33_2273933e52_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_7998706260 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_7998706260(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_7998706260"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_7998706260, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_7998706260:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_7998706260 = True
    try:
        def value_1():
            def invoke():
                return fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d(state)
            def clone():
                return value_1()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "STATIC_MODULE_MANIFEST_EXPORT", "./platform.ts", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l34_ff37ecc8ca_5 = _Cell(value_5)
        value_7 = local_t2p_l34_ff37ecc8ca_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c = False
def fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c, unit_8708833b1cd3
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_07350c588c = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_3935366076 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_3935366076(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_3935366076"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3935366076, unit_8897c54e0b55
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3935366076:
        from pcc_npm_zod.units import index_a07515f547 as unit_8897c54e0b55
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_3935366076 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09, unit_150b0a3505e0
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_77d47c1b09 = True
    _leaf_result = None
    value_1 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d = False
def fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d, unit_f0d83459cae0
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d:
        from harness._translated.units.packages.client.web.src import platform_0875dea7e8 as unit_f0d83459cae0
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_ae9ce10e0d = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_platform_ts_t2p__93f78ffba7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_seed_ts_t2p_fn_1_a149f28955(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_fn_1_a149f28955"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
    _leaf_result = None
    value_5 = local_t2p_l35_b2aa569bbd_0
    _leaf_result = value_5
    return _leaf_result

def fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, local_t2p_l43_afdf41e8b9_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_call_be3fa2128c"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
        local_t2p_l43_afdf41e8b9_4 = local_t2p_l43_afdf41e8b9_4._value if not local_t2p_l43_afdf41e8b9_4._state else local_t2p_l43_afdf41e8b9_4.get()
    try:
        value_6 = local_t2p_l39_f5e4bdac94_0
        value_7 = local_t2p_l43_afdf41e8b9_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l40_8779ef86a9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l41_2e65edf862_2
        value_12 = _Cell(value_11)
        value_13 = fn_packages_client_web_src_seed_ts_t2p_fn_1_a149f28955(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13 = False
def fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l47_e24738c294_3 = local_t2p_l47_e24738c294_3._value if not local_t2p_l47_e24738c294_3._state else local_t2p_l47_e24738c294_3.get()
    global _linked_fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_seed_ts_t2p_call_e786ba6d13 = True
    try:
        value_5 = local_t2p_l45_43479e4ff3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l47_e24738c294_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l44_98e87f3811_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l47_e24738c294_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l47_e24738c294_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_packages_client_web_src_seed_ts_platform_5339db6f55(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d = False
def fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, local_t2p_l51_495981ac44_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
        local_t2p_l49_dfa465f779_1 = local_t2p_l49_dfa465f779_1._value if not local_t2p_l49_dfa465f779_1._state else local_t2p_l49_dfa465f779_1.get()
        local_t2p_l51_495981ac44_3 = local_t2p_l51_495981ac44_3._value if not local_t2p_l51_495981ac44_3._state else local_t2p_l51_495981ac44_3.get()
    global _linked_fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_seed_ts_t2p_call_8515b1dd4d = True
    try:
        value_5 = local_t2p_l49_dfa465f779_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l51_495981ac44_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l48_6e13c3f6c3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l51_495981ac44_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l51_495981ac44_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_packages_client_web_src_seed_ts_compiled_d067baf6de(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l55_88de113ff7_3 = local_t2p_l55_88de113ff7_3._value if not local_t2p_l55_88de113ff7_3._state else local_t2p_l55_88de113ff7_3.get()
    try:
        value_5 = local_t2p_l53_5fc9cb59f5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l55_88de113ff7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l52_4223434bf1_0
        value_10 = _Cell(value_9)
        value_11 = fn_packages_client_web_src_seed_ts_getStati_c45166fe23(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_seed_ts_t2p_modu_7b9b31eefa(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_7b9b31eefa"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a = False
def fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a, unit_73e301235121
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_web_src_seed_ts_t2p_expo_c86056681a = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_call_a0ba006e2e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_seed_ts:1741", "getStaticModules", 0.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts__initial_e176bfee77 = False
def fn_packages_client_web_src_seed_ts__initial_e176bfee77(state) -> None:
    "Generated function: fn_packages_client_web_src_seed_ts__initial_e176bfee77"
    global _linked_fn_packages_client_web_src_seed_ts__initial_e176bfee77, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_seed_ts__initial_e176bfee77:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_seed_ts__initial_e176bfee77 = True
    try:
        value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_3dc9a372ba), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97(state)
            def clone():
                return value_4()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_d2b957ba97), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_packages_client_web_src_seed_ts_t2p_modu_047a527543(state)
            def clone():
                return value_8()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_047a527543, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_047a527543), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_packages_client_web_src_seed_ts_t2p_modu_7998706260(state)
            def clone():
                return value_10()
            return _Function(fn_packages_client_web_src_seed_ts_t2p_modu_7998706260, invoke, clone, state._function_code(fn_packages_client_web_src_seed_ts_t2p_modu_7998706260), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "packages/client/web/src/seed.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6 = False
def fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6(state):
    "Generated function: fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6"
    global _linked_fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_seed_ts_t2p_modu_34161729f6 = True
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

def fn_packages_client_web_src_seed_ts__initial_0990e5225c(state) -> None:
    "Generated function: fn_packages_client_web_src_seed_ts__initial_0990e5225c"
    try:
        value_1 = fn_packages_client_web_src_seed_ts__initial_e176bfee77(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
