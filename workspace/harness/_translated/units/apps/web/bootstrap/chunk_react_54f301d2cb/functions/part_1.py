# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3 = False
def fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, local_t2p_l143_6d81c35155_4, local_t2p_l144_afba9a0f90_5, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
        local_t2p_l144_afba9a0f90_5 = local_t2p_l144_afba9a0f90_5._value if not local_t2p_l144_afba9a0f90_5._state else local_t2p_l144_afba9a0f90_5.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3 = True
    try:
        value_7 = local_t2p_l139_5521bc3a57_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = local_t2p_l144_afba9a0f90_5
        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_9, True)
        return value_10
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c = False
def fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c(state, local_t2p_l619_1075a75d17_0, local_t2p_l620_e3a4465859_1, local_t2p_l621_978a7447ec_2, local_t2p_l622_45ac3b43a3_3, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c"
    if not _by_value:
        local_t2p_l619_1075a75d17_0 = local_t2p_l619_1075a75d17_0._value if not local_t2p_l619_1075a75d17_0._state else local_t2p_l619_1075a75d17_0.get()
        local_t2p_l620_e3a4465859_1 = local_t2p_l620_e3a4465859_1._value if not local_t2p_l620_e3a4465859_1._state else local_t2p_l620_e3a4465859_1.get()
        local_t2p_l621_978a7447ec_2 = local_t2p_l621_978a7447ec_2._value if not local_t2p_l621_978a7447ec_2._state else local_t2p_l621_978a7447ec_2.get()
        local_t2p_l622_45ac3b43a3_3 = local_t2p_l622_45ac3b43a3_3._value if not local_t2p_l622_45ac3b43a3_3._state else local_t2p_l622_45ac3b43a3_3.get()
    global _linked_fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c, unit_51fda80c043a, unit_c6ab4ad0ba78
    if not _linked_fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        _linked_fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c = True
    try:
        value_5 = local_t2p_l622_45ac3b43a3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l619_1075a75d17_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l620_e3a4465859_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l621_978a7447ec_2
        value_12 = local_t2p_l622_45ac3b43a3_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = local_t2p_l622_45ac3b43a3_3
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_fn_1931____9e44329e42(state, value_6, value_8, value_10, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0 = False
def fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0(state, local_t2p_l636_6650c94c34_0, local_t2p_l637_47b830c661_1, local_t2p_l638_6444e06f1d_2, local_t2p_l639_d53044111a_3, local_t2p_l640_85f8367caa_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0"
    if not _by_value:
        local_t2p_l640_85f8367caa_4 = local_t2p_l640_85f8367caa_4._value if not local_t2p_l640_85f8367caa_4._state else local_t2p_l640_85f8367caa_4.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "event", True, True)
        local_t2p_l641_85da2fe7a1_6 = value_6
        value_8 = local_t2p_l641_85da2fe7a1_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = "object"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "window", True, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        local_t2p_l642_998f1173c8_18 = value_18
        value_20 = local_t2p_l642_998f1173c8_18
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_23 = "function"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "ErrorEvent", True)
            value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_26, True)
            value_28 = value_27
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_24, value_29, True)
            value_31 = value_30
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
            value_22 = value_32
        else:
            value_33 = local_t2p_l642_998f1173c8_18
            value_22 = value_33
        value_34 = value_22
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_36 = local_t2p_l641_85da2fe7a1_6
            value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "ErrorEvent", True)
            value_39 = "error"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = _Cell(value_40)
            value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l643_9b82357b6d_42 = value_42
            value_44 = local_t2p_l643_9b82357b6d_42
            value_45 = 0.0
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
            value_48 = not (value_47)
            value_49 = value_48
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
            value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, "bubbles", value_50, True)
            value_52 = local_t2p_l643_9b82357b6d_42
            value_53 = 0.0
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
            value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54, True)
            value_56 = not (value_55)
            value_57 = value_56
            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
            value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_52, "cancelable", value_58, True)
            value_60 = local_t2p_l643_9b82357b6d_42
            value_61 = "object"
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
            value_63 = local_t2p_l640_85f8367caa_4
            value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_63, True)
            value_65 = value_64
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_62, value_66, True)
            value_68 = value_67
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
            local_t2p_l644_1fb6468999_69 = _Cell(value_69)
            while True:
                value_71 = True
                if not value_71:
                    break
                try:
                    value_72 = local_t2p_l644_1fb6468999_69._value if not local_t2p_l644_1fb6468999_69._state else local_t2p_l644_1fb6468999_69.get()
                    value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
                    if value_73:
                        def value_74():
                            nonlocal local_t2p_l640_85f8367caa_4
                            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_76 = local_t2p_l640_85f8367caa_4
                            value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_75, value_76, True)
                            value_78 = not (value_77)
                            value_79 = value_78
                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                            local_t2p_l644_1fb6468999_69._value = value_80
                            local_t2p_l644_1fb6468999_69._state = 0
                        value_74()
                    else:
                        def value_81():
                            nonlocal local_t2p_l640_85f8367caa_4
                            raise _Break()
                        value_81()
                    value_82 = local_t2p_l644_1fb6468999_69._value if not local_t2p_l644_1fb6468999_69._state else local_t2p_l644_1fb6468999_69.get()
                    value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
                    if value_83:
                        def value_84():
                            nonlocal local_t2p_l640_85f8367caa_4
                            value_85 = "string"
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                            value_87 = local_t2p_l640_85f8367caa_4
                            value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "message", True)
                            value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_88, True)
                            value_90 = value_89
                            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                            value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_86, value_91, True)
                            value_93 = value_92
                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                            local_t2p_l644_1fb6468999_69._value = value_94
                            local_t2p_l644_1fb6468999_69._state = 0
                        value_84()
                    else:
                        def value_95():
                            nonlocal local_t2p_l640_85f8367caa_4
                            raise _Break()
                        value_95()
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
            value_96 = local_t2p_l644_1fb6468999_69._value if not local_t2p_l644_1fb6468999_69._state else local_t2p_l644_1fb6468999_69.get()
            value_97 = value_96
            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_97, True)
            if value_98:
                value_100 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_102 = local_t2p_l640_85f8367caa_4
                value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "message", True)
                value_104 = _Cell(value_103)
                value_105 = _Vector([value_104], 1)
                local_t2p_l645_e74e9d1d11_105 = _Cell(value_105)
                value_107 = local_t2p_l645_e74e9d1d11_105
                value_108 = value_107
                value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_100, value_101, value_108, "String", True, True)
                value_99 = value_109
            else:
                value_110 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_112 = local_t2p_l640_85f8367caa_4
                value_113 = _Cell(value_112)
                value_114 = _Vector([value_113], 1)
                local_t2p_l646_9f9576e58c_114 = _Cell(value_114)
                value_116 = local_t2p_l646_9f9576e58c_114
                value_117 = value_116
                value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_110, value_111, value_117, "String", True, True)
                value_99 = value_118
            value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_60, "message", value_99, True)
            value_120 = local_t2p_l643_9b82357b6d_42
            value_121 = local_t2p_l640_85f8367caa_4
            value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_120, "error", value_121, True)
            value_123 = local_t2p_l643_9b82357b6d_42
            value_124 = value_123
            value_125 = _Cell(value_124)
            value_126 = _Vector([value_41, value_125], 2)
            local_t2p_l647_f7fab69391_126 = _Cell(value_126)
            value_128 = local_t2p_l647_f7fab69391_126
            value_129 = value_128
            value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_38, value_129, True)
            value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_36, value_130, True)
            value_132 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
            local_t2p_l648_ad779565a6_132 = value_132
            value_134 = local_t2p_l648_ad779565a6_132
            value_135 = "dispatchEvent"
            value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
            value_137 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_134, value_136, True)
            local_t2p_l649_05842a0753_137 = value_137
            value_139 = local_t2p_l648_ad779565a6_132
            value_140 = local_t2p_l649_05842a0753_137
            value_141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_139, value_140, True)
            local_t2p_l650_18d74559bc_141 = value_141
            value_143 = local_t2p_l650_18d74559bc_141
            value_144 = local_t2p_l648_ad779565a6_132
            value_145 = local_t2p_l649_05842a0753_137
            value_146 = local_t2p_l641_85da2fe7a1_6
            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
            value_148 = _Cell(value_147)
            value_149 = _Vector([value_148], 1)
            local_t2p_l651_34cfb1359f_149 = _Cell(value_149)
            value_151 = local_t2p_l651_34cfb1359f_149
            value_152 = value_151
            value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_143, value_144, value_145, value_152, True)
            value_154 = value_153
            value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_154, True)
            value_156 = not (value_155)
            value_157 = value_156
            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
            value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_158, True)
            if value_159:
                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_160
            else:
                pass
        else:
            value_161 = "object"
            value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
            value_163 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "process", True, True)
            value_164 = value_163
            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
            value_166 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_162, value_165, True)
            value_167 = value_166
            value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
            local_t2p_l652_5894f26a25_168 = value_168
            value_170 = local_t2p_l652_5894f26a25_168
            value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_170, True)
            if value_171:
                value_173 = "function"
                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
                value_175 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "process", True, True)
                value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_175, "emit", True)
                value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_176, True)
                value_178 = value_177
                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                value_180 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_174, value_179, True)
                value_181 = value_180
                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_181,))
                value_172 = value_182
            else:
                value_183 = local_t2p_l652_5894f26a25_168
                value_172 = value_183
            value_184 = value_172
            value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_184, True)
            if value_185:
                value_186 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "process", True, True)
                local_t2p_l653_07b27e793e_186 = value_186
                value_188 = local_t2p_l653_07b27e793e_186
                value_189 = "emit"
                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                value_191 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_188, value_190, True)
                local_t2p_l654_678a640f03_191 = value_191
                value_193 = local_t2p_l653_07b27e793e_186
                value_194 = local_t2p_l654_678a640f03_191
                value_195 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_193, value_194, True)
                local_t2p_l655_353af15445_195 = value_195
                value_197 = local_t2p_l655_353af15445_195
                value_198 = local_t2p_l653_07b27e793e_186
                value_199 = local_t2p_l654_678a640f03_191
                value_200 = "uncaughtException"
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                value_202 = _Cell(value_201)
                value_203 = local_t2p_l640_85f8367caa_4
                value_204 = _Cell(value_203)
                value_205 = _Vector([value_202, value_204], 2)
                local_t2p_l656_cd98ff9fb5_205 = _Cell(value_205)
                value_207 = local_t2p_l656_cd98ff9fb5_205
                value_208 = value_207
                value_209 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_197, value_198, value_199, value_208, True)
                value_210 = value_209
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_211
            else:
                pass
        value_212 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
        local_t2p_l657_7d4f4a1a81_212 = value_212
        value_214 = local_t2p_l657_7d4f4a1a81_212
        value_215 = "error"
        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
        value_217 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_214, value_216, True)
        local_t2p_l658_63d3135f75_217 = value_217
        value_219 = local_t2p_l657_7d4f4a1a81_212
        value_220 = local_t2p_l658_63d3135f75_217
        value_221 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_219, value_220, True)
        local_t2p_l659_baca5b472a_221 = value_221
        value_223 = local_t2p_l659_baca5b472a_221
        value_224 = local_t2p_l657_7d4f4a1a81_212
        value_225 = local_t2p_l658_63d3135f75_217
        value_226 = local_t2p_l640_85f8367caa_4
        value_227 = _Cell(value_226)
        value_228 = _Vector([value_227], 1)
        local_t2p_l660_4f8a1c8e3f_228 = _Cell(value_228)
        value_230 = local_t2p_l660_4f8a1c8e3f_228
        value_231 = value_230
        value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_223, value_224, value_225, value_231, True)
        value_233 = value_232
        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_234
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_7217____1fa006a839 = False
def fn_chunk_react_mjs_t2p_call_7217____1fa006a839(state, local_t2p_l661_e945fede9b_0, local_t2p_l662_a458eb8ed8_1, local_t2p_l663_97fcd78a94_2, local_t2p_l664_0e5f0726fa_3, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_7217____1fa006a839"
    if not _by_value:
        local_t2p_l661_e945fede9b_0 = local_t2p_l661_e945fede9b_0._value if not local_t2p_l661_e945fede9b_0._state else local_t2p_l661_e945fede9b_0.get()
        local_t2p_l662_a458eb8ed8_1 = local_t2p_l662_a458eb8ed8_1._value if not local_t2p_l662_a458eb8ed8_1._state else local_t2p_l662_a458eb8ed8_1.get()
        local_t2p_l663_97fcd78a94_2 = local_t2p_l663_97fcd78a94_2._value if not local_t2p_l663_97fcd78a94_2._state else local_t2p_l663_97fcd78a94_2.get()
        local_t2p_l664_0e5f0726fa_3 = local_t2p_l664_0e5f0726fa_3._value if not local_t2p_l664_0e5f0726fa_3._state else local_t2p_l664_0e5f0726fa_3.get()
    global _linked_fn_chunk_react_mjs_t2p_call_7217____1fa006a839, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_7217____1fa006a839:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_7217____1fa006a839 = True
    try:
        value_5 = local_t2p_l664_0e5f0726fa_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l661_e945fede9b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l662_a458eb8ed8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l663_97fcd78a94_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l664_0e5f0726fa_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a = False
def fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a(state, local_t2p_l720_5eb1284116_0, local_t2p_l721_7cc20d5e03_1, local_t2p_l722_eadf510c11_2, local_t2p_l723_b1605f31d7_3, local_t2p_l724_f6c3da6884_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a"
    if not _by_value:
        local_t2p_l724_f6c3da6884_4 = local_t2p_l724_f6c3da6884_4._value if not local_t2p_l724_f6c3da6884_4._state else local_t2p_l724_f6c3da6884_4.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a = True
    try:
        value_6 = local_t2p_l724_f6c3da6884_4
        return value_6
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234 = False
def fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234(state, local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1, local_t2p_l1009_59750beb02_2, local_t2p_l1010_9d06159309_3, local_t2p_l1011_0b8148a55f_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234"
    if not _by_value:
        local_t2p_l1007_cf393ce8a8_0 = local_t2p_l1007_cf393ce8a8_0._value if not local_t2p_l1007_cf393ce8a8_0._state else local_t2p_l1007_cf393ce8a8_0.get()
        local_t2p_l1008_bf0a245b94_1 = local_t2p_l1008_bf0a245b94_1._value if not local_t2p_l1008_bf0a245b94_1._state else local_t2p_l1008_bf0a245b94_1.get()
        local_t2p_l1009_59750beb02_2 = local_t2p_l1009_59750beb02_2._value if not local_t2p_l1009_59750beb02_2._state else local_t2p_l1009_59750beb02_2.get()
        local_t2p_l1010_9d06159309_3 = local_t2p_l1010_9d06159309_3._value if not local_t2p_l1010_9d06159309_3._state else local_t2p_l1010_9d06159309_3.get()
        local_t2p_l1011_0b8148a55f_4 = local_t2p_l1011_0b8148a55f_4._value if not local_t2p_l1011_0b8148a55f_4._state else local_t2p_l1011_0b8148a55f_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234, unit_51fda80c043a, unit_535fadb75e6a
    if not _linked_fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_e as unit_535fadb75e6a
        _linked_fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234 = True
    try:
        value_6 = local_t2p_l1007_cf393ce8a8_0
        value_7 = local_t2p_l1011_0b8148a55f_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1008_bf0a245b94_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1009_59750beb02_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1010_9d06159309_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1011_0b8148a55f_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_535fadb75e6a.fn_chunk_react_mjs_t2p_fn_12165____8d000575b1(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8 = False
def fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8(state, local_t2p_l1055_c754651b30_0, local_t2p_l1056_07a6cac437_1, local_t2p_l1057_38a370793d_2, local_t2p_l1058_45c2ad1b1e_3, local_t2p_l1059_28710943fe_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8"
    if not _by_value:
        local_t2p_l1055_c754651b30_0 = local_t2p_l1055_c754651b30_0._value if not local_t2p_l1055_c754651b30_0._state else local_t2p_l1055_c754651b30_0.get()
        local_t2p_l1056_07a6cac437_1 = local_t2p_l1056_07a6cac437_1._value if not local_t2p_l1056_07a6cac437_1._state else local_t2p_l1056_07a6cac437_1.get()
        local_t2p_l1057_38a370793d_2 = local_t2p_l1057_38a370793d_2._value if not local_t2p_l1057_38a370793d_2._state else local_t2p_l1057_38a370793d_2.get()
        local_t2p_l1058_45c2ad1b1e_3 = local_t2p_l1058_45c2ad1b1e_3._value if not local_t2p_l1058_45c2ad1b1e_3._state else local_t2p_l1058_45c2ad1b1e_3.get()
        local_t2p_l1059_28710943fe_4 = local_t2p_l1059_28710943fe_4._value if not local_t2p_l1059_28710943fe_4._state else local_t2p_l1059_28710943fe_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8, unit_448534836553, unit_51fda80c043a
    if not _linked_fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8 = True
    try:
        value_6 = local_t2p_l1055_c754651b30_0
        value_7 = local_t2p_l1059_28710943fe_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1056_07a6cac437_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1057_38a370793d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1058_45c2ad1b1e_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1059_28710943fe_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_12486____250dff92e8(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_13226____74b524c9c5 = False
def fn_chunk_react_mjs_t2p_call_13226____74b524c9c5(state, local_t2p_l1173_1088a66643_0, local_t2p_l1174_300cd6e339_1, local_t2p_l1175_28e549dce9_2, local_t2p_l1176_0132ea759c_3, local_t2p_l1177_430b8f22ad_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_13226____74b524c9c5"
    if not _by_value:
        local_t2p_l1173_1088a66643_0 = local_t2p_l1173_1088a66643_0._value if not local_t2p_l1173_1088a66643_0._state else local_t2p_l1173_1088a66643_0.get()
        local_t2p_l1174_300cd6e339_1 = local_t2p_l1174_300cd6e339_1._value if not local_t2p_l1174_300cd6e339_1._state else local_t2p_l1174_300cd6e339_1.get()
        local_t2p_l1175_28e549dce9_2 = local_t2p_l1175_28e549dce9_2._value if not local_t2p_l1175_28e549dce9_2._state else local_t2p_l1175_28e549dce9_2.get()
        local_t2p_l1176_0132ea759c_3 = local_t2p_l1176_0132ea759c_3._value if not local_t2p_l1176_0132ea759c_3._state else local_t2p_l1176_0132ea759c_3.get()
        local_t2p_l1177_430b8f22ad_4 = local_t2p_l1177_430b8f22ad_4._value if not local_t2p_l1177_430b8f22ad_4._state else local_t2p_l1177_430b8f22ad_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_13226____74b524c9c5, unit_51fda80c043a, unit_a50ec028897b
    if not _linked_fn_chunk_react_mjs_t2p_call_13226____74b524c9c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        _linked_fn_chunk_react_mjs_t2p_call_13226____74b524c9c5 = True
    try:
        value_6 = local_t2p_l1173_1088a66643_0
        value_7 = local_t2p_l1177_430b8f22ad_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1174_300cd6e339_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1175_28e549dce9_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1176_0132ea759c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1177_430b8f22ad_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1177_430b8f22ad_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_a50ec028897b.fn_chunk_react_mjs_t2p_fn_13226____a297bf1217(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs__initialization_____669d886ae3 = False
def fn_chunk_react_mjs__initialization_____669d886ae3(state) -> None:
    "Generated function: fn_chunk_react_mjs__initialization_____669d886ae3"
    global _linked_fn_chunk_react_mjs__initialization_____669d886ae3, unit_2224c8218ad9, unit_535fadb75e6a, unit_5f1acd6a945c, unit_a0352038d6de, unit_f7fbc2355203, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs__initialization_____669d886ae3:
        from harness._translated.units.apps.web.bootstrap import chunk_react_54f301d2cb as unit_2224c8218ad9
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_e as unit_535fadb75e6a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_f as unit_a0352038d6de
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_7 as unit_f7fbc2355203
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs__initialization_____669d886ae3 = True
    try:
        value_1 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_dependencies__24252ff69a(state)
            def clone():
                return value_2()
            return _Function(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_dependencies__24252ff69a, invoke, clone, state._function_code(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_dependencies__24252ff69a), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_a0352038d6de.fn_chunk_react_mjs_t2p_module_body____8454c83000(state)
            def clone():
                return value_4()
            return _Function(unit_a0352038d6de.fn_chunk_react_mjs_t2p_module_body____8454c83000, invoke, clone, state._function_code(unit_a0352038d6de.fn_chunk_react_mjs_t2p_module_body____8454c83000), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_535fadb75e6a.fn_chunk_react_mjs_t2p_module_exports____798847215a(state)
            def clone():
                return value_8()
            return _Function(unit_535fadb75e6a.fn_chunk_react_mjs_t2p_module_exports____798847215a, invoke, clone, state._function_code(unit_535fadb75e6a.fn_chunk_react_mjs_t2p_module_exports____798847215a), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_imports____e0d5e67e24(state)
            def clone():
                return value_10()
            return _Function(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_imports____e0d5e67e24, invoke, clone, state._function_code(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_imports____e0d5e67e24), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1 = False
def fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1(state):
    "Generated function: fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1"
    global _linked_fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1 = True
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
