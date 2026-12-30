# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_159748f518 = False
def fn_t2p_main_apps_desktop_src_welcome_window_159748f518(state, local_t2p_l36324_c1dc9becd9_0, local_t2p_l36325_538dbd8b93_1, local_t2p_l36326_b513c972b1_2, local_t2p_l36327_f7d191f525_3, local_t2p_l36328_dd8200fc02_4):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_159748f518"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_159748f518, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_ca9fd11e9478, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d, unit_edcfcb5b6843, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_159748f518:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_159748f518 = True
    with state._heap.frame(state, (local_t2p_l36324_c1dc9becd9_0, local_t2p_l36325_538dbd8b93_1, local_t2p_l36326_b513c972b1_2, local_t2p_l36327_f7d191f525_3, local_t2p_l36328_dd8200fc02_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l36329_6b7468f0d4_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l36329_6b7468f0d4_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l36329_6b7468f0d4_6
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("width")
                        _stmt_stack[-1].append(value_11)
                        value_12 = 600.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, value_11, value_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l36329_6b7468f0d4_6
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("height")
                        _stmt_stack[-1].append(value_19)
                        value_20 = 700.0
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, value_19, value_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l36329_6b7468f0d4_6
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("useContentSize")
                        _stmt_stack[-1].append(value_27)
                        value_28 = True
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, value_27, value_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l36329_6b7468f0d4_6
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("center")
                        _stmt_stack[-1].append(value_35)
                        value_36 = True
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, value_35, value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l36329_6b7468f0d4_6
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("resizable")
                        _stmt_stack[-1].append(value_43)
                        value_44 = False
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_42, value_43, value_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l36329_6b7468f0d4_6
                        value_49 = _storage._copy_722c8d56560652(value_48, False)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("maximizable")
                        _stmt_stack[-1].append(value_51)
                        value_52 = False
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, value_51, value_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l36329_6b7468f0d4_6
                        value_57 = _storage._copy_722c8d56560652(value_56, False)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("fullscreenable")
                        _stmt_stack[-1].append(value_59)
                        value_60 = False
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_58, value_59, value_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l36329_6b7468f0d4_6
                        value_65 = _storage._copy_722c8d56560652(value_64, False)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("show")
                        _stmt_stack[-1].append(value_67)
                        value_68 = False
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_66, value_67, value_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l36329_6b7468f0d4_6
                        value_73 = _storage._copy_722c8d56560652(value_72, False)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("title")
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l36328_dd8200fc02_4.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _storage._copy_722c8d56560652(value_76, False)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("messages")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("welcomeTitle")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_74, value_75, value_84)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l36329_6b7468f0d4_6
                        value_87 = _storage._copy_722c8d56560652(value_86, False)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("backgroundColor")
                        _stmt_stack[-1].append(value_89)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l36327_f7d191f525_3.get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = _storage._copy_722c8d56560652(value_90, False)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = "darwin"
                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_92, value_95)
                                value_97 = value_96
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                                _stmt_stack[-1].append(value_98)
                                local_t2p_l36330_abe7c077df_98 = value_98
                                _roots.scopes[-1].append(local_t2p_l36330_abe7c077df_98)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_100 = local_t2p_l36330_abe7c077df_98
                            value_101 = _storage._copy_722c8d56560652(value_100, False)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_102)
                            if value_103:
                                value_105 = local_t2p_l36330_abe7c077df_98
                                value_106 = _storage._copy_722c8d56560652(value_105, False)
                                _stmt_stack[-1].append(value_106)
                                value_104 = value_106
                            else:
                                value_107 = local_t2p_l36327_f7d191f525_3.get()
                                _stmt_stack[-1].append(value_107)
                                value_108 = _storage._copy_722c8d56560652(value_107, False)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = "win32"
                                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_109, value_112)
                                value_114 = value_113
                                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
                                _stmt_stack[-1].append(value_115)
                                value_104 = value_115
                            value_116 = _roots.keep(value_104)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_117)
                        if value_118:
                            value_120 = "#00000000"
                            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                            _stmt_stack[-1].append(value_121)
                            value_119 = value_121
                        else:
                            value_122 = "#FFFFFF"
                            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                            _stmt_stack[-1].append(value_123)
                            value_119 = value_123
                        value_124 = _Cell(value_119)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_88, value_89, value_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_126 = local_t2p_l36329_6b7468f0d4_6
                        value_127 = _storage._copy_722c8d56560652(value_126, False)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l36327_f7d191f525_3.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = _storage._copy_722c8d56560652(value_129, False)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = "linux"
                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_131, value_134)
                        value_136 = value_135
                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138)
                        if value_139:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_141)
                                    local_t2p_l36331_8e053bfc6e_141 = value_141
                                    _roots.scopes[-1].append(local_t2p_l36331_8e053bfc6e_141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_143 = local_t2p_l36331_8e053bfc6e_141
                                    value_144 = _storage._copy_722c8d56560652(value_143, False)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell("frame")
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = False
                                    value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_147,))
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_145, value_146, value_149)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l36331_8e053bfc6e_141
                                    value_152 = _storage._copy_722c8d56560652(value_151, False)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = _Cell("autoHideMenuBar")
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = True
                                    value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_155,))
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_153, value_154, value_157)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_159 = local_t2p_l36331_8e053bfc6e_141
                                value_160 = _storage._copy_722c8d56560652(value_159, False)
                                _stmt_stack[-1].append(value_160)
                                value_161 = value_160
                            value_140 = value_161
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_162 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_162)
                                    local_t2p_l36332_cd337e6525_162 = value_162
                                    _roots.scopes[-1].append(local_t2p_l36332_cd337e6525_162)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_164 = local_t2p_l36332_cd337e6525_162
                                value_165 = _storage._copy_722c8d56560652(value_164, False)
                                _stmt_stack[-1].append(value_165)
                                value_166 = value_165
                            value_140 = value_166
                        value_167 = _Cell(value_140)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_128, value_167)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_169 = local_t2p_l36329_6b7468f0d4_6
                        value_170 = _storage._copy_722c8d56560652(value_169, False)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = local_t2p_l36327_f7d191f525_3.get()
                        _stmt_stack[-1].append(value_172)
                        value_173 = _storage._copy_722c8d56560652(value_172, False)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = "darwin"
                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_174, value_177)
                        value_179 = value_178
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_179,))
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_181)
                        if value_182:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_184 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_184)
                                    local_t2p_l36333_a0efe708a2_184 = value_184
                                    _roots.scopes[-1].append(local_t2p_l36333_a0efe708a2_184)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_186 = local_t2p_l36333_a0efe708a2_184
                                    value_187 = _storage._copy_722c8d56560652(value_186, False)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell("titleBarStyle")
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = "hidden"
                                    value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_188, value_189, value_192)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_194 = local_t2p_l36333_a0efe708a2_184
                                    value_195 = _storage._copy_722c8d56560652(value_194, False)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell("trafficLightPosition")
                                    _stmt_stack[-1].append(value_197)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_198 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_198)
                                            local_t2p_l36334_b6fa3c40c2_198 = value_198
                                            _roots.scopes[-1].append(local_t2p_l36334_b6fa3c40c2_198)
                                        with _roots.heap.statement_context:
                                            value_200 = local_t2p_l36334_b6fa3c40c2_198
                                            value_201 = _storage._copy_722c8d56560652(value_200, False)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = _Cell(value_201)
                                            _stmt_stack[-1].append(value_202)
                                            value_203 = _Cell("x")
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = 21.0
                                            value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_204,))
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = _Cell(value_205)
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_202, value_203, value_206)
                                        with _roots.heap.statement_context:
                                            value_208 = local_t2p_l36334_b6fa3c40c2_198
                                            value_209 = _storage._copy_722c8d56560652(value_208, False)
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = _Cell(value_209)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = _Cell("y")
                                            _stmt_stack[-1].append(value_211)
                                            value_212 = 21.0
                                            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_212,))
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = _Cell(value_213)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_210, value_211, value_214)
                                        value_216 = local_t2p_l36334_b6fa3c40c2_198
                                        value_217 = _storage._copy_722c8d56560652(value_216, False)
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = value_217
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_196, value_197, value_219)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_221 = local_t2p_l36333_a0efe708a2_184
                                    value_222 = _storage._copy_722c8d56560652(value_221, False)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = _Cell(value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell("vibrancy")
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = "menu"
                                    value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = _Cell(value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_223, value_224, value_227)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_229 = local_t2p_l36333_a0efe708a2_184
                                    value_230 = _storage._copy_722c8d56560652(value_229, False)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _Cell("visualEffectState")
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = "active"
                                    value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_231, value_232, value_235)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_237 = local_t2p_l36333_a0efe708a2_184
                                value_238 = _storage._copy_722c8d56560652(value_237, False)
                                _stmt_stack[-1].append(value_238)
                                value_239 = value_238
                            value_183 = value_239
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_240 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_240)
                                    local_t2p_l36335_38a8bbbdb6_240 = value_240
                                    _roots.scopes[-1].append(local_t2p_l36335_38a8bbbdb6_240)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_242 = local_t2p_l36335_38a8bbbdb6_240
                                value_243 = _storage._copy_722c8d56560652(value_242, False)
                                _stmt_stack[-1].append(value_243)
                                value_244 = value_243
                            value_183 = value_244
                        value_245 = _Cell(value_183)
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_171, value_245)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_247 = local_t2p_l36329_6b7468f0d4_6
                        value_248 = _storage._copy_722c8d56560652(value_247, False)
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = local_t2p_l36327_f7d191f525_3.get()
                        _stmt_stack[-1].append(value_250)
                        value_251 = _storage._copy_722c8d56560652(value_250, False)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = "win32"
                        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_253,))
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_252, value_255)
                        value_257 = value_256
                        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_257,))
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_259)
                        if value_260:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_262 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_262)
                                    local_t2p_l36336_ebd66a2e18_262 = value_262
                                    _roots.scopes[-1].append(local_t2p_l36336_ebd66a2e18_262)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_264 = local_t2p_l36336_ebd66a2e18_262
                                    value_265 = _storage._copy_722c8d56560652(value_264, False)
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell("titleBarStyle")
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = "hidden"
                                    value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = _Cell(value_269)
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_266, value_267, value_270)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_272 = local_t2p_l36336_ebd66a2e18_262
                                    value_273 = _storage._copy_722c8d56560652(value_272, False)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell(value_273)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = _Cell("titleBarOverlay")
                                    _stmt_stack[-1].append(value_275)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_276 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_276)
                                            local_t2p_l36337_0da8eae1f1_276 = value_276
                                            _roots.scopes[-1].append(local_t2p_l36337_0da8eae1f1_276)
                                        with _roots.heap.statement_context:
                                            value_278 = local_t2p_l36337_0da8eae1f1_276
                                            value_279 = _storage._copy_722c8d56560652(value_278, False)
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = _Cell(value_279)
                                            _stmt_stack[-1].append(value_280)
                                            value_281 = _Cell("color")
                                            _stmt_stack[-1].append(value_281)
                                            value_282 = "#00000000"
                                            value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                                            _stmt_stack[-1].append(value_283)
                                            value_284 = _Cell(value_283)
                                            _stmt_stack[-1].append(value_284)
                                            value_285 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_280, value_281, value_284)
                                        with _roots.heap.statement_context:
                                            value_286 = local_t2p_l36337_0da8eae1f1_276
                                            value_287 = _storage._copy_722c8d56560652(value_286, False)
                                            _stmt_stack[-1].append(value_287)
                                            value_288 = _Cell(value_287)
                                            _stmt_stack[-1].append(value_288)
                                            value_289 = _Cell("symbolColor")
                                            _stmt_stack[-1].append(value_289)
                                            value_290 = "#0F1115"
                                            value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                                            _stmt_stack[-1].append(value_291)
                                            value_292 = _Cell(value_291)
                                            _stmt_stack[-1].append(value_292)
                                            value_293 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_288, value_289, value_292)
                                        with _roots.heap.statement_context:
                                            value_294 = local_t2p_l36337_0da8eae1f1_276
                                            value_295 = _storage._copy_722c8d56560652(value_294, False)
                                            _stmt_stack[-1].append(value_295)
                                            value_296 = _Cell(value_295)
                                            _stmt_stack[-1].append(value_296)
                                            value_297 = _Cell("height")
                                            _stmt_stack[-1].append(value_297)
                                            value_298 = 42.0
                                            value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_298,))
                                            _stmt_stack[-1].append(value_299)
                                            value_300 = _Cell(value_299)
                                            _stmt_stack[-1].append(value_300)
                                            value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_296, value_297, value_300)
                                        value_302 = local_t2p_l36337_0da8eae1f1_276
                                        value_303 = _storage._copy_722c8d56560652(value_302, False)
                                        _stmt_stack[-1].append(value_303)
                                        value_304 = value_303
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_274, value_275, value_305)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_307 = local_t2p_l36336_ebd66a2e18_262
                                    value_308 = _storage._copy_722c8d56560652(value_307, False)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = _Cell(value_308)
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = _Cell("backgroundMaterial")
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = "acrylic"
                                    value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = _Cell(value_312)
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_309, value_310, value_313)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_315 = local_t2p_l36336_ebd66a2e18_262
                                value_316 = _storage._copy_722c8d56560652(value_315, False)
                                _stmt_stack[-1].append(value_316)
                                value_317 = value_316
                            value_261 = value_317
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_318 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_318)
                                    local_t2p_l36338_b5ad92039c_318 = value_318
                                    _roots.scopes[-1].append(local_t2p_l36338_b5ad92039c_318)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_320 = local_t2p_l36338_b5ad92039c_318
                                value_321 = _storage._copy_722c8d56560652(value_320, False)
                                _stmt_stack[-1].append(value_321)
                                value_322 = value_321
                            value_261 = value_322
                        value_323 = _Cell(value_261)
                        _stmt_stack[-1].append(value_323)
                        value_324 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_249, value_323)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_325 = local_t2p_l36329_6b7468f0d4_6
                        value_326 = _storage._copy_722c8d56560652(value_325, False)
                        _stmt_stack[-1].append(value_326)
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell("webPreferences")
                        _stmt_stack[-1].append(value_328)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_329 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_329)
                                local_t2p_l36339_ec73520c9b_329 = value_329
                                _roots.scopes[-1].append(local_t2p_l36339_ec73520c9b_329)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_331 = local_t2p_l36339_ec73520c9b_329
                                value_332 = _storage._copy_722c8d56560652(value_331, False)
                                _stmt_stack[-1].append(value_332)
                                value_333 = _Cell(value_332)
                                _stmt_stack[-1].append(value_333)
                                value_334 = _Cell("preload")
                                _stmt_stack[-1].append(value_334)
                                value_335 = _Cell("fileURLToPath")
                                _stmt_stack[-1].append(value_335)
                                value_336 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_aa7ed07364(state, value_335)
                                _stmt_stack[-1].append(value_336)
                                value_337 = _Cell(value_336)
                                _stmt_stack[-1].append(value_337)
                                value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_338)
                                value_339 = _Cell(value_338)
                                _stmt_stack[-1].append(value_339)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_340 = _Cell("URL")
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = _Cell(True)
                                        _stmt_stack[-1].append(value_341)
                                        value_342 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_340, value_341)
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = _Cell(value_342)
                                        _stmt_stack[-1].append(value_343)
                                        def value_344():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_345 = "./preload-welcome.cjs"
                                                    value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
                                                    _stmt_stack[-1].append(value_346)
                                                    value_347 = _Cell(value_346)
                                                    _stmt_stack[-1].append(value_347)
                                                    value_348 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                                                    _stmt_stack[-1].append(value_348)
                                                    value_349 = _Cell(value_348)
                                                    _stmt_stack[-1].append(value_349)
                                                    value_350 = _Cell("file:///sources/deepseek-harness/apps/desktop/src/welcome-window.ts")
                                                    _stmt_stack[-1].append(value_350)
                                                    value_351 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleMetaAt_3759____2635f63545(state, value_349, value_350)
                                                    _stmt_stack[-1].append(value_351)
                                                    value_352 = _Cell(value_351)
                                                    _stmt_stack[-1].append(value_352)
                                                    value_353 = _Cell("url")
                                                    _stmt_stack[-1].append(value_353)
                                                    value_354 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_352, value_353)
                                                    _stmt_stack[-1].append(value_354)
                                                    value_355 = _Cell(value_354)
                                                    _stmt_stack[-1].append(value_355)
                                                    value_356 = _roots.keep(_Vector([value_347, value_355], 2))
                                                    local_t2p_l36340_19bca004a5_356 = _roots.bind(_Cell(value_356))
                                                value_358 = _roots.keep(local_t2p_l36340_19bca004a5_356)
                                                value_359 = value_358
                                            return value_359
                                        value_360 = _roots.keep(value_344())
                                        value_361 = _Cell(value_360)
                                        _stmt_stack[-1].append(value_361)
                                        value_362 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_343, value_361)
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = _Cell(value_362)
                                        _stmt_stack[-1].append(value_363)
                                        value_364 = _roots.keep(_Vector([value_363], 1))
                                        local_t2p_l36341_6035a9dad6_364 = _roots.bind(_Cell(value_364))
                                    value_366 = _roots.keep(local_t2p_l36341_6035a9dad6_364)
                                    value_367 = value_366
                                value_368 = _Cell(value_367)
                                _stmt_stack[-1].append(value_368)
                                value_369 = _Cell("fileURLToPath")
                                _stmt_stack[-1].append(value_369)
                                value_370 = _Cell(True)
                                _stmt_stack[-1].append(value_370)
                                value_371 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_337, value_339, value_368, value_369, value_370)
                                _stmt_stack[-1].append(value_371)
                                value_372 = _Cell(value_371)
                                _stmt_stack[-1].append(value_372)
                                value_373 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_333, value_334, value_372)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_374 = local_t2p_l36339_ec73520c9b_329
                                value_375 = _storage._copy_722c8d56560652(value_374, False)
                                _stmt_stack[-1].append(value_375)
                                value_376 = _Cell(value_375)
                                _stmt_stack[-1].append(value_376)
                                value_377 = _Cell("additionalArguments")
                                _stmt_stack[-1].append(value_377)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_378 = "--dsh-welcome-locale="
                                        value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_378,))
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = _Cell(value_379)
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = local_t2p_l36328_dd8200fc02_4.get()
                                        _stmt_stack[-1].append(value_381)
                                        value_382 = _storage._copy_722c8d56560652(value_381, False)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = _Cell(value_382)
                                        _stmt_stack[-1].append(value_383)
                                        value_384 = _Cell("id")
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_383, value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = _Cell(value_385)
                                        _stmt_stack[-1].append(value_386)
                                        value_387 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_386)
                                        _stmt_stack[-1].append(value_387)
                                        value_388 = _Cell(value_387)
                                        _stmt_stack[-1].append(value_388)
                                        value_389 = ""
                                        value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_389,))
                                        _stmt_stack[-1].append(value_390)
                                        value_391 = _Cell(value_390)
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_388, value_391)
                                        _stmt_stack[-1].append(value_392)
                                        value_393 = _Cell(value_392)
                                        _stmt_stack[-1].append(value_393)
                                        value_394 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_380, value_393)
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = _Cell(value_394)
                                        _stmt_stack[-1].append(value_395)
                                        value_396 = _roots.keep(_Vector([value_395], 1))
                                        local_t2p_l36342_f2037d77f7_396 = _roots.bind(_Cell(value_396))
                                    value_398 = _roots.keep(local_t2p_l36342_f2037d77f7_396)
                                    value_399 = value_398
                                value_400 = _Cell(value_399)
                                _stmt_stack[-1].append(value_400)
                                value_401 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_400)
                                _stmt_stack[-1].append(value_401)
                                value_402 = _Cell(value_401)
                                _stmt_stack[-1].append(value_402)
                                value_403 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_376, value_377, value_402)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_404 = local_t2p_l36339_ec73520c9b_329
                                value_405 = _storage._copy_722c8d56560652(value_404, False)
                                _stmt_stack[-1].append(value_405)
                                value_406 = _Cell(value_405)
                                _stmt_stack[-1].append(value_406)
                                value_407 = _Cell("nodeIntegration")
                                _stmt_stack[-1].append(value_407)
                                value_408 = False
                                value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_408,))
                                _stmt_stack[-1].append(value_409)
                                value_410 = _Cell(value_409)
                                _stmt_stack[-1].append(value_410)
                                value_411 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_406, value_407, value_410)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_412 = local_t2p_l36339_ec73520c9b_329
                                value_413 = _storage._copy_722c8d56560652(value_412, False)
                                _stmt_stack[-1].append(value_413)
                                value_414 = _Cell(value_413)
                                _stmt_stack[-1].append(value_414)
                                value_415 = _Cell("contextIsolation")
                                _stmt_stack[-1].append(value_415)
                                value_416 = True
                                value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_416,))
                                _stmt_stack[-1].append(value_417)
                                value_418 = _Cell(value_417)
                                _stmt_stack[-1].append(value_418)
                                value_419 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_414, value_415, value_418)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_420 = local_t2p_l36339_ec73520c9b_329
                                value_421 = _storage._copy_722c8d56560652(value_420, False)
                                _stmt_stack[-1].append(value_421)
                                value_422 = _Cell(value_421)
                                _stmt_stack[-1].append(value_422)
                                value_423 = _Cell("sandbox")
                                _stmt_stack[-1].append(value_423)
                                value_424 = True
                                value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_424,))
                                _stmt_stack[-1].append(value_425)
                                value_426 = _Cell(value_425)
                                _stmt_stack[-1].append(value_426)
                                value_427 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_422, value_423, value_426)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_428 = local_t2p_l36339_ec73520c9b_329
                                value_429 = _storage._copy_722c8d56560652(value_428, False)
                                _stmt_stack[-1].append(value_429)
                                value_430 = _Cell(value_429)
                                _stmt_stack[-1].append(value_430)
                                value_431 = _Cell("webSecurity")
                                _stmt_stack[-1].append(value_431)
                                value_432 = True
                                value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_432,))
                                _stmt_stack[-1].append(value_433)
                                value_434 = _Cell(value_433)
                                _stmt_stack[-1].append(value_434)
                                value_435 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_430, value_431, value_434)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_436 = local_t2p_l36339_ec73520c9b_329
                            value_437 = _storage._copy_722c8d56560652(value_436, False)
                            _stmt_stack[-1].append(value_437)
                            value_438 = value_437
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_327, value_328, value_439)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_441 = local_t2p_l36329_6b7468f0d4_6
                    value_442 = _storage._copy_722c8d56560652(value_441, False)
                    _stmt_stack[-1].append(value_442)
                    value_443 = value_442
                _roots.operands[0].append(value_443)
                return value_443
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_444)
                return value_444
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3 = False
def fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3, unit_5f1acd6a945c, unit_ca9fd11e9478, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_7f7dff54b3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_eff3b5e3bd = False
def fn_t2p_main_apps_desktop_src_welcome_window_eff3b5e3bd(state, local_t2p_l36353_b0de9f9d88_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_eff3b5e3bd"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_eff3b5e3bd, unit_0471400225de, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_eff3b5e3bd:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_eff3b5e3bd = True
    with state._heap.frame(state, (local_t2p_l36353_b0de9f9d88_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_2 = local_t2p_l36353_b0de9f9d88_0.get()
                                _stmt_stack[-1].append(value_2)
                                value_3 = _Cell(value_2)
                                _stmt_stack[-1].append(value_3)
                                value_4 = _Cell("operations_2387")
                                _stmt_stack[-1].append(value_4)
                                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, value_4)
                                _stmt_stack[-1].append(value_5)
                                local_t2p_l36354_e99f148498_5 = value_5
                                _roots.scopes[-1].append(local_t2p_l36354_e99f148498_5)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l36354_e99f148498_5
                                value_8 = _storage._copy_722c8d56560652(value_7, False)
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = "analytics"
                                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_12)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l36355_34eaf6f3f9_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l36355_34eaf6f3f9_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l36354_e99f148498_5
                                value_16 = _storage._copy_722c8d56560652(value_15, False)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l36355_34eaf6f3f9_13
                                value_19 = _storage._copy_722c8d56560652(value_18, False)
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_20)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l36356_1b538d2b89_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l36356_1b538d2b89_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = local_t2p_l36356_1b538d2b89_21
                            value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                            value_25 = value_24 == 0
                            value_26 = value_25
                            if not value_25:
                                value_27 = local_t2p_l36356_1b538d2b89_21
                                value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                                value_29 = value_28 == 1
                                value_26 = value_29
                            if value_26:
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_31)
                                value_30 = value_31
                            else:
                                value_32 = local_t2p_l36356_1b538d2b89_21
                                value_33 = _storage._copy_722c8d56560652(value_32, False)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l36354_e99f148498_5
                                value_36 = _storage._copy_722c8d56560652(value_35, False)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l36355_34eaf6f3f9_13
                                value_39 = _storage._copy_722c8d56560652(value_38, False)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_41 = "auth_page_view"
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        def value_44():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    _stmt_stack[-1].append(value_45)
                                                    local_t2p_l36357_5b07887c1f_45 = value_45
                                                    _roots.scopes[-1].append(local_t2p_l36357_5b07887c1f_45)
                                                value_47 = local_t2p_l36357_5b07887c1f_45
                                                value_48 = _storage._copy_722c8d56560652(value_47, False)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = value_48
                                            return value_49
                                        value_50 = _roots.keep(value_44())
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _roots.keep(_Vector([value_43, value_51], 2))
                                        local_t2p_l36358_232c82f6de_52 = _roots.bind(_Cell(value_52))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_54 = _roots.keep(local_t2p_l36358_232c82f6de_52)
                                    value_55 = value_54
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_37, value_40, value_56)
                                _stmt_stack[-1].append(value_57)
                                value_30 = value_57
                            value_58 = _roots.keep(value_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l36353_b0de9f9d88_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63():
                    def invoke(argument0):
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_b074c094d4(state, _Cell(argument0))
                    def clone():
                        return value_63()
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_b074c094d4, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_b074c094d4), (state, ))
                value_64 = _roots.keep(value_63())
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_5ffafa3162 = False
def fn_t2p_main_apps_desktop_src_welcome_window_5ffafa3162(state, local_t2p_l36469_60162a0e4e_0, local_t2p_l36470_6df0307c7e_1, local_t2p_l36471_7d199cdd1d_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_5ffafa3162"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_5ffafa3162, unit_0df8c66bf139, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_5ffafa3162:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_4 as unit_0df8c66bf139
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_5ffafa3162 = True
    with state._heap.frame(state, (local_t2p_l36469_60162a0e4e_0, local_t2p_l36470_6df0307c7e_1, local_t2p_l36471_7d199cdd1d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36471_7d199cdd1d_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l36469_60162a0e4e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l36470_6df0307c7e_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_4c75bf92c2(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_4c75bf92c2, invoke, clone, state._function_code(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_4c75bf92c2), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_42552b1d21 = False
def fn_t2p_main_apps_desktop_src_welcome_window_42552b1d21(state, local_t2p_l36557_d1016b3da8_0, local_t2p_l36558_0b3bc7f09c_1, local_t2p_l36559_e8b5026981_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_42552b1d21"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_42552b1d21, unit_51fda80c043a, unit_6cc3b33a9887, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_42552b1d21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_9 as unit_6cc3b33a9887
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_42552b1d21 = True
    with state._heap.frame(state, (local_t2p_l36557_d1016b3da8_0, local_t2p_l36558_0b3bc7f09c_1, local_t2p_l36559_e8b5026981_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36559_e8b5026981_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l36557_d1016b3da8_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l36560_f698cb30a9_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l36560_f698cb30a9_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l36560_f698cb30a9_8
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "startSignIn"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l36561_c740354a46_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l36561_c740354a46_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l36560_f698cb30a9_8
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l36561_c740354a46_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l36562_053566f9a7_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l36562_053566f9a7_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l36562_053566f9a7_24
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l36560_f698cb30a9_8
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l36561_c740354a46_16
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = _Vector([], 0)
                            local_t2p_l36563_81ea056adc_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l36563_81ea056adc_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_31, value_34, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l36559_e8b5026981_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l36557_d1016b3da8_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l36558_0b3bc7f09c_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0, capture1):
                    def invoke(argument2):
                        return unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_4f68e7241e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        return value_50(value_52, value_54)
                    return _Function(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_4f68e7241e, invoke, clone, state._function_code(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_4f68e7241e), (state, capture0, capture1,))
                value_55 = _roots.keep(value_50(value_47, value_49))
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_fc7b4eab3c = False
def fn_t2p_main_apps_desktop_src_welcome_window_fc7b4eab3c(state, local_t2p_l36571_0e78d97bd2_0, local_t2p_l36572_0d7312fdc3_1, local_t2p_l36573_a47d0c9d93_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_fc7b4eab3c"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_fc7b4eab3c, unit_69df59563998, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_fc7b4eab3c:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_a as unit_69df59563998
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_fc7b4eab3c = True
    with state._heap.frame(state, (local_t2p_l36571_0e78d97bd2_0, local_t2p_l36572_0d7312fdc3_1, local_t2p_l36573_a47d0c9d93_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36573_a47d0c9d93_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("event_4762")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l36573_a47d0c9d93_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l36573_a47d0c9d93_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l36571_0e78d97bd2_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l36572_0d7312fdc3_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_079bf585d2(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_079bf585d2, invoke, clone, state._function_code(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_079bf585d2), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_a3d7741c3d = False
def fn_t2p_main_apps_desktop_src_welcome_window_a3d7741c3d(state, local_t2p_l36588_6c54dec371_0, local_t2p_l36589_07dfda9f6a_1, local_t2p_l36590_9a2720a813_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_a3d7741c3d"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_a3d7741c3d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_a3d7741c3d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_a3d7741c3d = True
    with state._heap.frame(state, (local_t2p_l36588_6c54dec371_0, local_t2p_l36589_07dfda9f6a_1, local_t2p_l36590_9a2720a813_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36590_9a2720a813_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_8bde1955d3 = False
def fn_t2p_main_apps_desktop_src_welcome_window_8bde1955d3(state, local_t2p_l36641_04b0e00ab7_0, local_t2p_l36642_52261ef4c0_1, local_t2p_l36643_c3d12a136e_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_8bde1955d3"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_8bde1955d3, unit_232313f05355, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_8bde1955d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_8bde1955d3 = True
    with state._heap.frame(state, (local_t2p_l36641_04b0e00ab7_0, local_t2p_l36642_52261ef4c0_1, local_t2p_l36643_c3d12a136e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36643_c3d12a136e_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l36644_c6a52e0c15_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l36644_c6a52e0c15_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l36644_c6a52e0c15_6
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("ok")
                        _stmt_stack[-1].append(value_11)
                        value_12 = False
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, value_11, value_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = local_t2p_l36644_c6a52e0c15_6
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l36643_c3d12a136e_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l36641_04b0e00ab7_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l36642_52261ef4c0_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_0c4acee423(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_0c4acee423, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_0c4acee423), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4de5a0306a = False
def fn_t2p_main_apps_desktop_src_welcome_window_4de5a0306a(state, local_t2p_l36729_67114cfc8e_0, local_t2p_l36730_b68975608f_1, local_t2p_l36731_aeae2f3049_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4de5a0306a"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4de5a0306a, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b2bd8b789688, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4de5a0306a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4de5a0306a = True
    with state._heap.frame(state, (local_t2p_l36729_67114cfc8e_0, local_t2p_l36730_b68975608f_1, local_t2p_l36731_aeae2f3049_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36731_aeae2f3049_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l36729_67114cfc8e_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l36732_865b57d8a3_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l36732_865b57d8a3_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l36732_865b57d8a3_8
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "analytics"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l36733_d2167a1f2a_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l36733_d2167a1f2a_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l36732_865b57d8a3_8
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l36733_d2167a1f2a_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l36734_b385b3bc16_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l36734_b385b3bc16_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l36734_b385b3bc16_24
                    value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                    value_28 = value_27 == 0
                    value_29 = value_28
                    if not value_28:
                        value_30 = local_t2p_l36734_b385b3bc16_24
                        value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                        value_32 = value_31 == 1
                        value_29 = value_32
                    if value_29:
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_34)
                        value_33 = value_34
                    else:
                        value_35 = local_t2p_l36734_b385b3bc16_24
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l36732_865b57d8a3_8
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l36733_d2167a1f2a_16
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l36731_aeae2f3049_2.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell("eventName_3488")
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                        _stmt_stack[-1].append(value_49)
                                        local_t2p_l36735_18a5c1a66a_49 = value_49
                                        _roots.scopes[-1].append(local_t2p_l36735_18a5c1a66a_49)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_51 = local_t2p_l36735_18a5c1a66a_49
                                        value_52 = _storage._copy_722c8d56560652(value_51, False)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell("button_name")
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l36731_aeae2f3049_2.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell("attributes_3508")
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_56, value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell("button_name")
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, value_54, value_62)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_64 = local_t2p_l36735_18a5c1a66a_49
                                    value_65 = _storage._copy_722c8d56560652(value_64, False)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = value_65
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _roots.keep(_Vector([value_48, value_67], 2))
                                local_t2p_l36736_5ec67061ad_68 = _roots.bind(_Cell(value_68))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_70 = _roots.keep(local_t2p_l36736_5ec67061ad_68)
                            value_71 = value_70
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_40, value_43, value_72)
                        _stmt_stack[-1].append(value_73)
                        value_33 = value_73
                    value_74 = _roots.keep(value_33)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l36731_aeae2f3049_2.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l36729_67114cfc8e_0.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l36730_b68975608f_1.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                def value_83(capture0, capture1):
                    def invoke(argument2):
                        return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_c53d1ee93b(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_84 = capture0.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture1.get()
                        value_87 = _Cell(value_86)
                        return value_83(value_85, value_87)
                    return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_c53d1ee93b, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_c53d1ee93b), (state, capture0, capture1,))
                value_88 = _roots.keep(value_83(value_80, value_82))
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_78, value_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_6ffce62711 = False
def fn_t2p_main_apps_desktop_src_welcome_window_6ffce62711(state, local_t2p_l36737_c832e88546_0, local_t2p_l36738_88c1a441ae_1, local_t2p_l36739_9600b53900_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_6ffce62711"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_6ffce62711, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_6ffce62711:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_6ffce62711 = True
    with state._heap.frame(state, (local_t2p_l36737_c832e88546_0, local_t2p_l36738_88c1a441ae_1, local_t2p_l36739_9600b53900_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36739_9600b53900_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l36737_c832e88546_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l36738_88c1a441ae_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_main_apps_desktop_src_welcome_window_4de5a0306a(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_t2p_main_apps_desktop_src_welcome_window_4de5a0306a, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_welcome_window_4de5a0306a), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_8c87016479 = False
def fn_t2p_main_apps_desktop_src_welcome_window_8c87016479(state, local_t2p_l36740_1ff649038c_0, local_t2p_l36741_1db36c496d_1, local_t2p_l36742_007f36ae90_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_8c87016479"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_8c87016479, unit_6cc3b33a9887, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_8c87016479:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_9 as unit_6cc3b33a9887
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_8c87016479 = True
    with state._heap.frame(state, (local_t2p_l36740_1ff649038c_0, local_t2p_l36741_1db36c496d_1, local_t2p_l36742_007f36ae90_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36742_007f36ae90_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l36742_007f36ae90_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l36740_1ff649038c_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l36741_1db36c496d_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_aa603d8c82(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_aa603d8c82, invoke, clone, state._function_code(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_aa603d8c82), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_9, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_96d966f3d0 = False
def fn_t2p_main_apps_desktop_src_welcome_window_96d966f3d0(state, local_t2p_l36757_e50722410e_0, local_t2p_l36758_869cd626d0_1, local_t2p_l36759_dfab55895f_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_96d966f3d0"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_96d966f3d0, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d, unit_f1a2a2acaf48
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_96d966f3d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_96d966f3d0 = True
    with state._heap.frame(state, (local_t2p_l36757_e50722410e_0, local_t2p_l36758_869cd626d0_1, local_t2p_l36759_dfab55895f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36759_dfab55895f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Error")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = "desktop welcome: invalid analytics event"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l36760_43976c2104_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l36760_43976c2104_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_9, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l36759_dfab55895f_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l36757_e50722410e_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l36758_869cd626d0_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_08de582f87(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_08de582f87, invoke, clone, state._function_code(unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_08de582f87), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_6821d84171 = False
def fn_t2p_main_apps_desktop_src_welcome_window_6821d84171(state, local_t2p_l36816_d29d17fde1_0, local_t2p_l36817_8b478de1eb_1, local_t2p_l36818_ca9117de86_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_6821d84171"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_6821d84171, unit_41ac5c69043b, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_6821d84171:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_5 as unit_41ac5c69043b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_6821d84171 = True
    with state._heap.frame(state, (local_t2p_l36816_d29d17fde1_0, local_t2p_l36817_8b478de1eb_1, local_t2p_l36818_ca9117de86_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36818_ca9117de86_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("eventName_3488")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l36818_ca9117de86_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l36818_ca9117de86_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l36816_d29d17fde1_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l36817_8b478de1eb_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_adca0c545f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_adca0c545f, invoke, clone, state._function_code(unit_41ac5c69043b.fn_t2p_main_apps_desktop_src_welcome_window_adca0c545f), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4347d5d156 = False
def fn_t2p_main_apps_desktop_src_welcome_window_4347d5d156(state, local_t2p_l36896_37c628ca00_0, local_t2p_l36897_82a0a437d2_1, local_t2p_l36898_40bab81c9d_2, local_t2p_l36899_1bec3c7280_3, local_t2p_l36900_c0050b791e_4):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4347d5d156"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4347d5d156, unit_724c510fddfa
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4347d5d156:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4347d5d156 = True
    with state._heap.frame(state, (local_t2p_l36896_37c628ca00_0, local_t2p_l36897_82a0a437d2_1, local_t2p_l36898_40bab81c9d_2, local_t2p_l36899_1bec3c7280_3, local_t2p_l36900_c0050b791e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l36896_37c628ca00_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l36900_c0050b791e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l36897_82a0a437d2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l36898_40bab81c9d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_f8125f2ede(state, value_7, value_9, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
