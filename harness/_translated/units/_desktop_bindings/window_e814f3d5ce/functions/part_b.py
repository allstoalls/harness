# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_ori_f749aaa6ba = False
def fn_t2p_main__desktop_bindings_window_ts_ori_f749aaa6ba(state, local_t2p_l37050_e778ff724a_0, local_t2p_l37051_41da57e722_1, local_t2p_l37052_d748409af0_2, local_t2p_l37053_24ce912485_3, local_t2p_l37054_2ead0f51f7_4, local_t2p_l37055_c83f6e2f03_5, local_t2p_l37056_a4ea256fbf_6, local_t2p_l37057_bd32f96724_7, local_t2p_l37058_d3cf2272be_8, local_t2p_l37059_32623f0063_9, local_t2p_l37060_c0e0066816_10):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_ori_f749aaa6ba"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_ori_f749aaa6ba, unit_232313f05355, unit_349e32780bd5, unit_51fda80c043a, unit_55b411a462a0, unit_7b3fe7ddb961, unit_966180b1a7d2, unit_a28d0c353178, unit_a3874a32cfb8, unit_a3f5c78ce292, unit_a8eea383906b, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d2a42a20f141, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d, unit_fa6768f26563
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_ori_f749aaa6ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_4 as unit_349e32780bd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_f as unit_55b411a462a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_6 as unit_966180b1a7d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_c as unit_a3874a32cfb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_a as unit_a8eea383906b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_0 as unit_d2a42a20f141
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main__desktop_bindings_window_ts_ori_f749aaa6ba = True
    with state._heap.frame(state, (local_t2p_l37050_e778ff724a_0, local_t2p_l37051_41da57e722_1, local_t2p_l37052_d748409af0_2, local_t2p_l37053_24ce912485_3, local_t2p_l37054_2ead0f51f7_4, local_t2p_l37055_c83f6e2f03_5, local_t2p_l37056_a4ea256fbf_6, local_t2p_l37057_bd32f96724_7, local_t2p_l37058_d3cf2272be_8, local_t2p_l37059_32623f0063_9, local_t2p_l37060_c0e0066816_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("CREDENTIALS_RESET_ARGUMENT")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l37061_e1f306525b_14 = value_14
                _roots.scopes[-1].append(local_t2p_l37061_e1f306525b_14)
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
                value_16 = _Cell("analyticsEnabled")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l37062_9a225c5112_18 = value_18
                _roots.scopes[-1].append(local_t2p_l37062_9a225c5112_18)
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
                value_20 = _Cell("track")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l37063_7013b2a06f_22 = value_22
                _roots.scopes[-1].append(local_t2p_l37063_7013b2a06f_22)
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
                value_24 = _Cell("pendingWelcomeNotice")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l37064_0f1c80f78c_26 = value_26
                _roots.scopes[-1].append(local_t2p_l37064_0f1c80f78c_26)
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
                value_28 = local_t2p_l37061_e1f306525b_14
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = "--credentials-reset"
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_32)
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
                value_34 = local_t2p_l37062_9a225c5112_18
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = False
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_38)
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
                value_40 = local_t2p_l37063_7013b2a06f_22
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("track")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(2.0)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l37053_24ce912485_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l37062_9a225c5112_18
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_51debfd448(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _storage._copy_722c8d56560652(value_50, True)
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        return value_49(value_52, value_54)
                    return _Function(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_51debfd448, invoke, clone, state._function_code(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_51debfd448), (state, capture0, capture1,))
                value_55 = _roots.keep(value_49(value_46, value_48))
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, value_42, value_43, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_58)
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
                value_60 = local_t2p_l37064_0f1c80f78c_26
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l37060_c0e0066816_10.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell("argv")
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l37065_69415f0010_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l37065_69415f0010_66)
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
                        value_68 = local_t2p_l37065_69415f0010_66
                        value_69 = _storage._copy_722c8d56560652(value_68, False)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = "includes"
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_70, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l37066_485721ea28_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l37066_485721ea28_74)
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
                        value_76 = local_t2p_l37065_69415f0010_66
                        value_77 = _storage._copy_722c8d56560652(value_76, False)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l37066_485721ea28_74
                        value_80 = _storage._copy_722c8d56560652(value_79, False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_78, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l37067_edd7c5f22a_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l37067_edd7c5f22a_82)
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
                    value_84 = local_t2p_l37067_edd7c5f22a_82
                    value_85 = _storage._copy_722c8d56560652(value_84, False)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l37065_69415f0010_66
                    value_88 = _storage._copy_722c8d56560652(value_87, False)
                    _stmt_stack[-1].append(value_88)
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = local_t2p_l37066_485721ea28_74
                    value_91 = _storage._copy_722c8d56560652(value_90, False)
                    _stmt_stack[-1].append(value_91)
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_93 = local_t2p_l37061_e1f306525b_14
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _roots.keep(_Vector([value_96], 1))
                            local_t2p_l37068_55994622b1_97 = _roots.bind(_Cell(value_97))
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
                        value_99 = _roots.keep(local_t2p_l37068_55994622b1_97)
                        value_100 = value_99
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_86, value_89, value_92, value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = value_102
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_104)
                if value_105:
                    value_107 = "credentials-reset"
                    value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                    _stmt_stack[-1].append(value_108)
                    value_106 = value_108
                else:
                    value_109 = _Cell("undefined")
                    _stmt_stack[-1].append(value_109)
                    value_110 = _Cell(True)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_109, value_110)
                    _stmt_stack[-1].append(value_111)
                    value_106 = value_111
                value_112 = _Cell(value_106)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_112)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_114)
                        local_t2p_l37069_500364f3fb_114 = value_114
                        _roots.scopes[-1].append(local_t2p_l37069_500364f3fb_114)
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
                        value_116 = local_t2p_l37069_500364f3fb_114
                        value_117 = _storage._copy_722c8d56560652(value_116, False)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("analytics")
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l37063_7013b2a06f_22
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_118, value_119, value_123)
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
                        value_125 = local_t2p_l37069_500364f3fb_114
                        value_126 = _storage._copy_722c8d56560652(value_125, False)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("analyticsEnabled")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("analyticsEnabled")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(0.0)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("")
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(False)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(True)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l37062_9a225c5112_18
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        def value_136(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_a3874a32cfb8.fn_t2p_main__desktop_bindings_window_ts_t2p_10525080d6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_137 = capture0.get()
                                value_138 = _Cell(value_137)
                                return value_136(value_138)
                            return _Function(unit_a3874a32cfb8.fn_t2p_main__desktop_bindings_window_ts_t2p_10525080d6, invoke, clone, state._function_code(unit_a3874a32cfb8.fn_t2p_main__desktop_bindings_window_ts_t2p_10525080d6), (state, capture0,))
                        value_139 = _roots.keep(value_136(value_135))
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_129, value_130, value_131, value_132, value_133, value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_127, value_128, value_142)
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
                        value_144 = local_t2p_l37069_500364f3fb_114
                        value_145 = _storage._copy_722c8d56560652(value_144, False)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell("takeNotice")
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("takeNotice")
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(0.0)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("")
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(False)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(True)
                        _stmt_stack[-1].append(value_152)
                        value_153 = local_t2p_l37064_0f1c80f78c_26
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        def value_155(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_12dc44ed9a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_156 = capture0.get()
                                value_157 = _Cell(value_156)
                                return value_155(value_157)
                            return _Function(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_12dc44ed9a, invoke, clone, state._function_code(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_12dc44ed9a), (state, capture0,))
                        value_158 = _roots.keep(value_155(value_154))
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_148, value_149, value_150, value_151, value_152, value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_146, value_147, value_161)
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
                        value_163 = local_t2p_l37069_500364f3fb_114
                        value_164 = _storage._copy_722c8d56560652(value_163, False)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell("startSignIn")
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell("startSignIn")
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(0.0)
                        _stmt_stack[-1].append(value_168)
                        value_169 = local_t2p_l37053_24ce912485_3.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = _storage._copy_722c8d56560652(value_169, False)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = local_t2p_l37056_a4ea256fbf_6.get()
                        _stmt_stack[-1].append(value_172)
                        value_173 = _storage._copy_722c8d56560652(value_172, False)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = local_t2p_l37057_bd32f96724_7.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = _storage._copy_722c8d56560652(value_175, False)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        def value_178(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_349e32780bd5.fn_t2p_main__desktop_bindings_window_ts_t2p_0d1bd05171(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_179 = capture0.get()
                                value_180 = _storage._copy_722c8d56560652(value_179, True)
                                value_181 = _Cell(value_180)
                                value_182 = capture1.get()
                                value_183 = _storage._copy_722c8d56560652(value_182, True)
                                value_184 = _Cell(value_183)
                                value_185 = capture2.get()
                                value_186 = _storage._copy_722c8d56560652(value_185, True)
                                value_187 = _Cell(value_186)
                                return value_178(value_181, value_184, value_187)
                            return _Function(unit_349e32780bd5.fn_t2p_main__desktop_bindings_window_ts_t2p_0d1bd05171, invoke, clone, state._function_code(unit_349e32780bd5.fn_t2p_main__desktop_bindings_window_ts_t2p_0d1bd05171), (state, capture0, capture1, capture2,))
                        value_188 = _roots.keep(value_178(value_171, value_174, value_177))
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, value_167, value_168, value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_165, value_166, value_191)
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
                        value_193 = local_t2p_l37069_500364f3fb_114
                        value_194 = _storage._copy_722c8d56560652(value_193, False)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell("cancelSignIn")
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("cancelSignIn")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(1.0)
                        _stmt_stack[-1].append(value_198)
                        value_199 = local_t2p_l37053_24ce912485_3.get()
                        _stmt_stack[-1].append(value_199)
                        value_200 = _storage._copy_722c8d56560652(value_199, False)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        def value_202(capture0):
                            def invoke(argument1, argument2):
                                return unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_7b96d3e82f(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_203 = capture0.get()
                                value_204 = _storage._copy_722c8d56560652(value_203, True)
                                value_205 = _Cell(value_204)
                                return value_202(value_205)
                            return _Function(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_7b96d3e82f, invoke, clone, state._function_code(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_7b96d3e82f), (state, capture0,))
                        value_206 = _roots.keep(value_202(value_201))
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, value_197, value_198, value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_195, value_196, value_209)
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
                        value_211 = local_t2p_l37069_500364f3fb_114
                        value_212 = _storage._copy_722c8d56560652(value_211, False)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("copySignInLink")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell("copySignInLink")
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(1.0)
                        _stmt_stack[-1].append(value_216)
                        value_217 = local_t2p_l37053_24ce912485_3.get()
                        _stmt_stack[-1].append(value_217)
                        value_218 = _storage._copy_722c8d56560652(value_217, False)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = local_t2p_l37058_d3cf2272be_8.get()
                        _stmt_stack[-1].append(value_220)
                        value_221 = _storage._copy_722c8d56560652(value_220, False)
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = local_t2p_l37059_32623f0063_9.get()
                        _stmt_stack[-1].append(value_223)
                        value_224 = _storage._copy_722c8d56560652(value_223, False)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        def value_226(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_101020a853(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_227 = capture0.get()
                                value_228 = _storage._copy_722c8d56560652(value_227, True)
                                value_229 = _Cell(value_228)
                                value_230 = capture1.get()
                                value_231 = _storage._copy_722c8d56560652(value_230, True)
                                value_232 = _Cell(value_231)
                                value_233 = capture2.get()
                                value_234 = _storage._copy_722c8d56560652(value_233, True)
                                value_235 = _Cell(value_234)
                                return value_226(value_229, value_232, value_235)
                            return _Function(unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_101020a853, invoke, clone, state._function_code(unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_101020a853), (state, capture0, capture1, capture2,))
                        value_236 = _roots.keep(value_226(value_219, value_222, value_225))
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, value_215, value_216, value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_213, value_214, value_239)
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
                        value_241 = local_t2p_l37069_500364f3fb_114
                        value_242 = _storage._copy_722c8d56560652(value_241, False)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("saveApiKey")
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell("saveApiKey")
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(1.0)
                        _stmt_stack[-1].append(value_246)
                        value_247 = local_t2p_l37053_24ce912485_3.get()
                        _stmt_stack[-1].append(value_247)
                        value_248 = _storage._copy_722c8d56560652(value_247, False)
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = local_t2p_l37054_2ead0f51f7_4.get()
                        _stmt_stack[-1].append(value_250)
                        value_251 = _storage._copy_722c8d56560652(value_250, False)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = local_t2p_l37055_c83f6e2f03_5.get()
                        _stmt_stack[-1].append(value_253)
                        value_254 = _storage._copy_722c8d56560652(value_253, False)
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        def value_256(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_a8eea383906b.fn_t2p_main__desktop_bindings_window_ts_t2p_10aa74ac5a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_257 = capture0.get()
                                value_258 = _storage._copy_722c8d56560652(value_257, True)
                                value_259 = _Cell(value_258)
                                value_260 = capture1.get()
                                value_261 = _storage._copy_722c8d56560652(value_260, True)
                                value_262 = _Cell(value_261)
                                value_263 = capture2.get()
                                value_264 = _storage._copy_722c8d56560652(value_263, True)
                                value_265 = _Cell(value_264)
                                return value_256(value_259, value_262, value_265)
                            return _Function(unit_a8eea383906b.fn_t2p_main__desktop_bindings_window_ts_t2p_10aa74ac5a, invoke, clone, state._function_code(unit_a8eea383906b.fn_t2p_main__desktop_bindings_window_ts_t2p_10aa74ac5a), (state, capture0, capture1, capture2,))
                        value_266 = _roots.keep(value_256(value_249, value_252, value_255))
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, value_245, value_246, value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_243, value_244, value_269)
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
                        value_271 = local_t2p_l37069_500364f3fb_114
                        value_272 = _storage._copy_722c8d56560652(value_271, False)
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell("skip")
                        _stmt_stack[-1].append(value_274)
                        value_275 = local_t2p_l37055_c83f6e2f03_5.get()
                        _stmt_stack[-1].append(value_275)
                        value_276 = _storage._copy_722c8d56560652(value_275, False)
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_273, value_274, value_277)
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
                    value_279 = local_t2p_l37069_500364f3fb_114
                    value_280 = _storage._copy_722c8d56560652(value_279, False)
                    _stmt_stack[-1].append(value_280)
                    value_281 = value_280
                _roots.operands[0].append(value_281)
                return value_281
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
                value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_282)
                return value_282
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_4ec3b5a875 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_4ec3b5a875(state, local_t2p_l37122_5e4cf5da34_0, local_t2p_l37123_6f02df4ea3_1, local_t2p_l37124_0b29988c2d_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_4ec3b5a875"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_4ec3b5a875, unit_a28d0c353178, unit_cddd78860b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_4ec3b5a875:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_d as unit_cddd78860b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_4ec3b5a875 = True
    with state._heap.frame(state, (local_t2p_l37122_5e4cf5da34_0, local_t2p_l37123_6f02df4ea3_1, local_t2p_l37124_0b29988c2d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37124_0b29988c2d_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("event_369")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("event")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, value_6, value_7, value_8)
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
                value_10 = local_t2p_l37124_0b29988c2d_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l37122_5e4cf5da34_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l37123_6f02df4ea3_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1):
                    def invoke(argument2):
                        return unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_85ceacd41f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _storage._copy_722c8d56560652(value_18, True)
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_17(value_20, value_22)
                    return _Function(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_85ceacd41f, invoke, clone, state._function_code(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_85ceacd41f), (state, capture0, capture1,))
                value_23 = _roots.keep(value_17(value_14, value_16))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_24)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_03e39d4ad1 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_03e39d4ad1(state, local_t2p_l37125_d31db89c4b_0, local_t2p_l37126_ed07f16fcd_1, local_t2p_l37127_8175436102_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_03e39d4ad1"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_03e39d4ad1, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_03e39d4ad1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_03e39d4ad1 = True
    with state._heap.frame(state, (local_t2p_l37125_d31db89c4b_0, local_t2p_l37126_ed07f16fcd_1, local_t2p_l37127_8175436102_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37127_8175436102_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("attributes_307")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37127_8175436102_2.get()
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
                value_12 = local_t2p_l37127_8175436102_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37125_d31db89c4b_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l37126_ed07f16fcd_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_main__desktop_bindings_window_ts_t2p_4ec3b5a875(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_722c8d56560652(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        return value_19(value_22, value_24)
                    return _Function(fn_t2p_main__desktop_bindings_window_ts_t2p_4ec3b5a875, invoke, clone, state._function_code(fn_t2p_main__desktop_bindings_window_ts_t2p_4ec3b5a875), (state, capture0, capture1,))
                value_25 = _roots.keep(value_19(value_16, value_18))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_26)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d46738e738 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_d46738e738(state, local_t2p_l37131_84398a2d1c_0, local_t2p_l37132_075469f88c_1, local_t2p_l37133_e9f3215112_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_d46738e738"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d46738e738, unit_1e91cc601b85, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d46738e738:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_5 as unit_1e91cc601b85
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d46738e738 = True
    with state._heap.frame(state, (local_t2p_l37131_84398a2d1c_0, local_t2p_l37132_075469f88c_1, local_t2p_l37133_e9f3215112_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37133_e9f3215112_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("eventName_293")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37133_e9f3215112_2.get()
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
                value_12 = local_t2p_l37133_e9f3215112_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37131_84398a2d1c_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l37132_075469f88c_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1):
                    def invoke(argument2):
                        return unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_b56629cc64(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_722c8d56560652(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        return value_19(value_22, value_24)
                    return _Function(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_b56629cc64, invoke, clone, state._function_code(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_b56629cc64), (state, capture0, capture1,))
                value_25 = _roots.keep(value_19(value_16, value_18))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_26)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6cd5ac12d7 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_6cd5ac12d7(state, local_t2p_l37216_91a1f979a6_0, local_t2p_l37217_77e2fc04b0_1) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_6cd5ac12d7"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6cd5ac12d7, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6cd5ac12d7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6cd5ac12d7 = True
    with state._heap.frame(state, (local_t2p_l37216_91a1f979a6_0, local_t2p_l37217_77e2fc04b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l37217_77e2fc04b0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cc47019e10 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_cc47019e10(state, local_t2p_l37267_e35162d772_0, local_t2p_l37268_12cd060857_1, local_t2p_l37269_eb6b41e551_2, local_t2p_l37270_aaef189c72_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_cc47019e10"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cc47019e10, unit_349e32780bd5, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cc47019e10:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_4 as unit_349e32780bd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cc47019e10 = True
    with state._heap.frame(state, (local_t2p_l37267_e35162d772_0, local_t2p_l37268_12cd060857_1, local_t2p_l37269_eb6b41e551_2, local_t2p_l37270_aaef189c72_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37270_aaef189c72_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Error")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = "desktop welcome: login link is unavailable"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l37271_1347dcfc77_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l37271_1347dcfc77_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_10, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_20)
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
                value_22 = local_t2p_l37270_aaef189c72_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l37267_e35162d772_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l37268_12cd060857_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l37269_eb6b41e551_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_349e32780bd5.fn_t2p_main__desktop_bindings_window_ts_t2p_06b817c43b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_722c8d56560652(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _storage._copy_722c8d56560652(value_40, True)
                        value_42 = _Cell(value_41)
                        return value_33(value_36, value_39, value_42)
                    return _Function(unit_349e32780bd5.fn_t2p_main__desktop_bindings_window_ts_t2p_06b817c43b, invoke, clone, state._function_code(unit_349e32780bd5.fn_t2p_main__desktop_bindings_window_ts_t2p_06b817c43b), (state, capture0, capture1, capture2,))
                value_43 = _roots.keep(value_33(value_26, value_29, value_32))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_44)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5145712e91 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_5145712e91(state, local_t2p_l37336_4069ca204a_0, local_t2p_l37337_94862fb179_1, local_t2p_l37338_32a0d4d9eb_2, local_t2p_l37339_fc473b3ffa_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_5145712e91"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5145712e91, unit_2e76a4fa00f0, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5145712e91:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_3 as unit_2e76a4fa00f0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5145712e91 = True
    with state._heap.frame(state, (local_t2p_l37336_4069ca204a_0, local_t2p_l37337_94862fb179_1, local_t2p_l37338_32a0d4d9eb_2, local_t2p_l37339_fc473b3ffa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37339_fc473b3ffa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37339_fc473b3ffa_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l37336_4069ca204a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37337_94862fb179_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l37338_32a0d4d9eb_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_2e76a4fa00f0.fn_t2p_main__desktop_bindings_window_ts_t2p_02d346bc1f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_722c8d56560652(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _storage._copy_722c8d56560652(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, True)
                        value_29 = _Cell(value_28)
                        return value_20(value_23, value_26, value_29)
                    return _Function(unit_2e76a4fa00f0.fn_t2p_main__desktop_bindings_window_ts_t2p_02d346bc1f, invoke, clone, state._function_code(unit_2e76a4fa00f0.fn_t2p_main__desktop_bindings_window_ts_t2p_02d346bc1f), (state, capture0, capture1, capture2,))
                value_30 = _roots.keep(value_20(value_13, value_16, value_19))
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_6, value_10, value_31)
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
