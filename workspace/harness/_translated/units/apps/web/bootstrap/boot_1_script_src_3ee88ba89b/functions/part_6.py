# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_1_script_src_mjs_t2p_call_11181____ed9a1c6339 = False
def fn_boot_1_script_src_mjs_t2p_call_11181____ed9a1c6339(state, local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, local_t2p_l553_2a47907632_2, local_t2p_l554_0f472eb6b2_3, local_t2p_l555_dfdcbc3755_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_11181____ed9a1c6339"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_11181____ed9a1c6339, unit_58ae29564c0d, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_11181____ed9a1c6339:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_11181____ed9a1c6339 = True
    with state._heap.frame(state, (local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, local_t2p_l553_2a47907632_2, local_t2p_l554_0f472eb6b2_3, local_t2p_l555_dfdcbc3755_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l551_4aa9d21e64_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l555_dfdcbc3755_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l552_26016538c9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l553_2a47907632_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l554_0f472eb6b2_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l555_dfdcbc3755_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l555_dfdcbc3755_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_fn_11181____2df5f3ccde(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_21418____780f5849a3 = False
def fn_boot_1_script_src_mjs_t2p_fn_21418____780f5849a3(state, local_t2p_l649_05842a0753_0, local_t2p_l650_18d74559bc_1, local_t2p_l651_34cfb1359f_2, local_t2p_l652_5894f26a25_3, local_t2p_l653_07b27e793e_4, local_t2p_l654_678a640f03_5, local_t2p_l655_353af15445_6, local_t2p_l656_cd98ff9fb5_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_21418____780f5849a3"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_21418____780f5849a3, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_21418____780f5849a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_21418____780f5849a3 = True
    with state._heap.frame(state, (local_t2p_l649_05842a0753_0, local_t2p_l650_18d74559bc_1, local_t2p_l651_34cfb1359f_2, local_t2p_l652_5894f26a25_3, local_t2p_l653_07b27e793e_4, local_t2p_l654_678a640f03_5, local_t2p_l655_353af15445_6, local_t2p_l656_cd98ff9fb5_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("message")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l657_7d4f4a1a81_11 = value_11
                _roots.scopes[-1].append(local_t2p_l657_7d4f4a1a81_11)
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
                value_13 = _Cell("reason")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l658_63d3135f75_15 = value_15
                _roots.scopes[-1].append(local_t2p_l658_63d3135f75_15)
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
                value_17 = local_t2p_l657_7d4f4a1a81_11
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l649_05842a0753_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l656_cd98ff9fb5_7.get()
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_26], 1)
                        local_t2p_l659_baca5b472a_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l659_baca5b472a_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("describeError")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_22, value_24, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_35)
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
                value_37 = local_t2p_l658_63d3135f75_15
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l657_7d4f4a1a81_11
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l660_4f8a1c8e3f_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l660_4f8a1c8e3f_41)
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
                        value_43 = local_t2p_l660_4f8a1c8e3f_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = "startsWith"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l661_e945fede9b_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l661_e945fede9b_48)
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
                        value_50 = local_t2p_l660_4f8a1c8e3f_41
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l661_e945fede9b_48
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l662_a458eb8ed8_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l662_a458eb8ed8_54)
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
                    value_56 = local_t2p_l662_a458eb8ed8_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l660_4f8a1c8e3f_41
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l661_e945fede9b_48
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l650_18d74559bc_1.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _roots.keep(_Vector([value_65], 1))
                            local_t2p_l663_97fcd78a94_66 = _roots.bind(_Cell(value_66))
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
                        value_68 = _roots.keep(local_t2p_l663_97fcd78a94_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_73)
                if value_74:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_76 = local_t2p_l657_7d4f4a1a81_11
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                            _stmt_stack[-1].append(value_78)
                            local_t2p_l664_0e5f0726fa_78 = value_78
                            _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_78)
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
                            value_80 = local_t2p_l664_0e5f0726fa_78
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = "slice"
                            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_81, value_84)
                            _stmt_stack[-1].append(value_85)
                            local_t2p_l665_f03452befc_85 = value_85
                            _roots.scopes[-1].append(local_t2p_l665_f03452befc_85)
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
                            value_87 = local_t2p_l664_0e5f0726fa_78
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l665_f03452befc_85
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_88, value_90)
                            _stmt_stack[-1].append(value_91)
                            local_t2p_l666_e16dd55cc3_91 = value_91
                            _roots.scopes[-1].append(local_t2p_l666_e16dd55cc3_91)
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
                        value_93 = local_t2p_l666_e16dd55cc3_91
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l664_0e5f0726fa_78
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l665_f03452befc_85
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        with _roots.heap.scope_context:
                            try:
                                value_99 = 16.0
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
                                value_101 = _Cell(value_100)
                                value_102 = _Vector([value_101], 1)
                                local_t2p_l667_78a377b956_102 = _roots.bind(_Cell(value_102))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_104 = _roots.keep(local_t2p_l667_78a377b956_102)
                            value_105 = value_104
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_94, value_96, value_98, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = value_107
                    value_75 = value_108
                else:
                    value_109 = local_t2p_l657_7d4f4a1a81_11
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                    _stmt_stack[-1].append(value_111)
                    value_75 = value_111
                value_112 = _Cell(value_75)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_112)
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
                        value_114 = local_t2p_l658_63d3135f75_15
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                        _stmt_stack[-1].append(value_116)
                        local_t2p_l668_105b601752_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l668_105b601752_116)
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
                        value_118 = local_t2p_l668_105b601752_116
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = "includes"
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_119, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l669_b5eb9cb06d_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l669_b5eb9cb06d_123)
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
                        value_125 = local_t2p_l668_105b601752_116
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l669_b5eb9cb06d_123
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_126, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l670_82db0306ec_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l670_82db0306ec_129)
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
                    value_131 = local_t2p_l670_82db0306ec_129
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = local_t2p_l668_105b601752_116
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = local_t2p_l669_b5eb9cb06d_123
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    with _roots.heap.scope_context:
                        try:
                            value_137 = local_t2p_l655_353af15445_6.get()
                            value_138 = _Cell(value_137)
                            value_139 = _Vector([value_138], 1)
                            local_t2p_l671_de96e09137_139 = _roots.bind(_Cell(value_139))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_141 = _roots.keep(local_t2p_l671_de96e09137_139)
                        value_142 = value_141
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_132, value_134, value_136, value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = value_144
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                if value_147:
                    value_149 = local_t2p_l658_63d3135f75_15
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                    _stmt_stack[-1].append(value_151)
                    value_148 = value_151
                else:
                    value_152 = ""
                    value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                    _stmt_stack[-1].append(value_153)
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = local_t2p_l655_353af15445_6.get()
                    _stmt_stack[-1].append(value_155)
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_154, value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = ": "
                    value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                    _stmt_stack[-1].append(value_162)
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = local_t2p_l658_63d3135f75_15
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = ""
                    value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                    _stmt_stack[-1].append(value_171)
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_169, value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_163, value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = _Cell(value_175)
                    _stmt_stack[-1].append(value_176)
                    value_177 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_160, value_176)
                    _stmt_stack[-1].append(value_177)
                    value_148 = value_177
                _roots.operands[0].append(value_148)
                return value_148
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
                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_178)
                return value_178
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_22070____56eceae4eb = False
def fn_boot_1_script_src_mjs_t2p_call_22070____56eceae4eb(state, local_t2p_l769_9461ad846f_0, local_t2p_l770_844ab64cac_1, local_t2p_l771_ef86241590_2, local_t2p_l772_01e028b4d2_3, local_t2p_l773_25a2d54c13_4, local_t2p_l774_f1bfee5ad1_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_22070____56eceae4eb"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_22070____56eceae4eb, unit_75a536f41d06, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_22070____56eceae4eb:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_22070____56eceae4eb = True
    with state._heap.frame(state, (local_t2p_l769_9461ad846f_0, local_t2p_l770_844ab64cac_1, local_t2p_l771_ef86241590_2, local_t2p_l772_01e028b4d2_3, local_t2p_l773_25a2d54c13_4, local_t2p_l774_f1bfee5ad1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l769_9461ad846f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l770_844ab64cac_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l774_f1bfee5ad1_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l771_ef86241590_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l772_01e028b4d2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l774_f1bfee5ad1_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_fn_22070____e08e884c67(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_288e0a63f3 = False
def fn_boot_1_script_src_mjs_t2p_async_22277_22_288e0a63f3(state, local_t2p_l807_11a7516021_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22277_22_288e0a63f3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_288e0a63f3, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_288e0a63f3:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_288e0a63f3 = True
    with state._heap.frame(state, (local_t2p_l807_11a7516021_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l807_11a7516021_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_22277_22_c144737efe(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_22277_22_c144737efe, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_22277_22_c144737efe), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_6)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_39685____fd35f61942 = False
def fn_boot_1_script_src_mjs_t2p_fn_39685____fd35f61942(state, local_t2p_l867_d5f4830ac0_0, local_t2p_l868_2819ecb2dc_1, local_t2p_l869_068c6b426f_2, local_t2p_l870_1c97df3b8c_3, local_t2p_l871_93477ab4a2_4, local_t2p_l872_b37558516d_5, local_t2p_l873_0f0d041dcc_6, local_t2p_l874_6b05b47c9c_7, local_t2p_l875_a1e9e482e6_8):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_39685____fd35f61942"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_39685____fd35f61942, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_39685____fd35f61942:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_39685____fd35f61942 = True
    with state._heap.frame(state, (local_t2p_l867_d5f4830ac0_0, local_t2p_l868_2819ecb2dc_1, local_t2p_l869_068c6b426f_2, local_t2p_l870_1c97df3b8c_3, local_t2p_l871_93477ab4a2_4, local_t2p_l872_b37558516d_5, local_t2p_l873_0f0d041dcc_6, local_t2p_l874_6b05b47c9c_7, local_t2p_l875_a1e9e482e6_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l868_2819ecb2dc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l876_47a0f54ff9_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l876_47a0f54ff9_14)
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
                                value_16 = local_t2p_l876_47a0f54ff9_14
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("manifest")
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l867_d5f4830ac0_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_25 = local_t2p_l875_a1e9e482e6_8.get()
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = _Cell(value_25)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell("boot")
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _roots.keep(_Vector([value_29], 1))
                                        local_t2p_l877_419d30831f_30 = _roots.bind(_Cell(value_30))
                                    value_32 = _roots.keep(local_t2p_l877_419d30831f_30)
                                    value_33 = value_32
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("parseBootManifest")
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(True)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_22, value_24, value_34, value_35, value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_17, value_18, value_38)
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
                                value_40 = local_t2p_l876_47a0f54ff9_14
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("staticModules")
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l875_a1e9e482e6_8.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("staticModules")
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_41, value_42, value_47)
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
                                value_49 = local_t2p_l876_47a0f54ff9_14
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("registrationTarget")
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l873_0f0d041dcc_6.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_50, value_51, value_53)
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
                                value_55 = local_t2p_l876_47a0f54ff9_14
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell("bootstrapModule")
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l874_6b05b47c9c_7.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_56, value_57, value_59)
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
                                value_61 = local_t2p_l876_47a0f54ff9_14
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l875_a1e9e482e6_8.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell("loadBundle")
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                with _roots.heap.scope_context:
                                    try:
                                        value_68 = 0.0
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = value_70
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_67, value_72)
                                value_74 = value_73
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_76)
                                if value_77:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_79 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_79)
                                            local_t2p_l878_8a378dbd45_79 = value_79
                                            _roots.scopes[-1].append(local_t2p_l878_8a378dbd45_79)
                                        value_81 = local_t2p_l878_8a378dbd45_79
                                        value_82 = value_81
                                    value_78 = value_82
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_83)
                                            local_t2p_l879_00509f165a_83 = value_83
                                            _roots.scopes[-1].append(local_t2p_l879_00509f165a_83)
                                        with _roots.heap.statement_context:
                                            value_85 = local_t2p_l879_00509f165a_83
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell("loadBundle")
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = local_t2p_l875_a1e9e482e6_8.get()
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _Cell("loadBundle")
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_92)
                                        value_94 = local_t2p_l879_00509f165a_83
                                        value_95 = value_94
                                    value_78 = value_95
                                value_96 = _Cell(value_78)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_62, value_96)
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
                                value_98 = local_t2p_l876_47a0f54ff9_14
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = local_t2p_l875_a1e9e482e6_8.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell("resolveAsset")
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                with _roots.heap.scope_context:
                                    try:
                                        value_105 = 0.0
                                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_105,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = value_107
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_104, value_109)
                                value_111 = value_110
                                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_111,))
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_113)
                                if value_114:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_116 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_116)
                                            local_t2p_l880_52670afae0_116 = value_116
                                            _roots.scopes[-1].append(local_t2p_l880_52670afae0_116)
                                        value_118 = local_t2p_l880_52670afae0_116
                                        value_119 = value_118
                                    value_115 = value_119
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_120 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_120)
                                            local_t2p_l881_b4a7eb71be_120 = value_120
                                            _roots.scopes[-1].append(local_t2p_l881_b4a7eb71be_120)
                                        with _roots.heap.statement_context:
                                            value_122 = local_t2p_l881_b4a7eb71be_120
                                            value_123 = _Cell(value_122)
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = _Cell("resolveAsset")
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = local_t2p_l875_a1e9e482e6_8.get()
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = _Cell(value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _Cell("resolveAsset")
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = _Cell(value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_123, value_124, value_129)
                                        value_131 = local_t2p_l881_b4a7eb71be_120
                                        value_132 = value_131
                                    value_115 = value_132
                                value_133 = _Cell(value_115)
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_99, value_133)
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
                            value_135 = local_t2p_l876_47a0f54ff9_14
                            value_136 = value_135
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _roots.keep(_Vector([value_137], 1))
                        local_t2p_l882_9d551eadc5_138 = _roots.bind(_Cell(value_138))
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
                    value_140 = _roots.keep(local_t2p_l882_9d551eadc5_138)
                    value_141 = value_140
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_13, value_142)
                _stmt_stack[-1].append(value_143)
                _roots.operands[0].append(value_143)
                return value_143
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
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_144)
                return value_144
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_8657848ea3 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_775_8657848ea3(state, local_t2p_l984_4cbc439eff_0, local_t2p_l985_b7ab385b8e_1, local_t2p_l986_7abf4359b2_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_775_8657848ea3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_8657848ea3, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_8657848ea3:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_8657848ea3 = True
    with state._heap.frame(state, (local_t2p_l984_4cbc439eff_0, local_t2p_l985_b7ab385b8e_1, local_t2p_l986_7abf4359b2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l986_7abf4359b2_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:7751:7758:arguments")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l986_7abf4359b2_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_5, value_6, value_10)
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
                value_12 = local_t2p_l986_7abf4359b2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l984_4cbc439eff_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l985_b7ab385b8e_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_7410_775_3d76ec2a48(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_7410_775_3d76ec2a48, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_7410_775_3d76ec2a48), (state, capture0, capture1,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_23c9927d10 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_775_23c9927d10(state, local_t2p_l991_c63456b38a_0, local_t2p_l992_84ffb169fd_1, local_t2p_l993_41c02d6681_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_775_23c9927d10"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_23c9927d10, unit_969820d42421, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_23c9927d10:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_23c9927d10 = True
    with state._heap.frame(state, (local_t2p_l991_c63456b38a_0, local_t2p_l992_84ffb169fd_1, local_t2p_l993_41c02d6681_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l993_41c02d6681_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:7751:7758:arguments")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, value_5, value_6)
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
                value_8 = local_t2p_l993_41c02d6681_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l991_c63456b38a_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l992_84ffb169fd_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_7410_775_461f2fd9c2(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_7410_775_461f2fd9c2, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_7410_775_461f2fd9c2), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_20)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_756_41ac358889 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_756_41ac358889(state, local_t2p_l1037_810c09e7d3_0, local_t2p_l1038_e517f62b16_1, local_t2p_l1039_1785849b0e_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_756_41ac358889"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_756_41ac358889, unit_75a536f41d06, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_756_41ac358889:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_756_41ac358889 = True
    with state._heap.frame(state, (local_t2p_l1037_810c09e7d3_0, local_t2p_l1038_e517f62b16_1, local_t2p_l1039_1785849b0e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = local_t2p_l1039_1785849b0e_2.get()
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(value_4)
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell("row_7418")
                            _stmt_stack[-1].append(value_6)
                            value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell("isolation")
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("script")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                            if value_15:
                                value_17 = "iframe"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                                _stmt_stack[-1].append(value_18)
                                value_16 = value_18
                            else:
                                value_19 = "main"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_16 = value_20
                            local_t2p_l1040_4a3a623d6b_20 = value_16
                            _roots.scopes[-1].append(local_t2p_l1040_4a3a623d6b_20)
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
                            value_22 = local_t2p_l1039_1785849b0e_2.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("place_7523")
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_23, value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l1040_4a3a623d6b_20
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_28)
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
                        value_30 = local_t2p_l1040_4a3a623d6b_20
                        value_31 = value_30
                    value_32 = _roots.keep(value_31)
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
                value_33 = local_t2p_l1039_1785849b0e_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1037_810c09e7d3_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1038_e517f62b16_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                def value_39(capture0, capture1):
                    def invoke(argument2):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_7410_761_a66897a7be(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture1.get()
                        value_43 = _Cell(value_42)
                        return value_39(value_41, value_43)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_7410_761_a66897a7be, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_7410_761_a66897a7be), (state, capture0, capture1,))
                value_44 = _roots.keep(value_39(value_36, value_38))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_45)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_751_e297b9e797 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_751_e297b9e797(state, local_t2p_l1060_b52a25be5c_0, local_t2p_l1061_5e89641294_1, local_t2p_l1062_6b4fc901c6_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_751_e297b9e797"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_751_e297b9e797, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_751_e297b9e797:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_751_e297b9e797 = True
    with state._heap.frame(state, (local_t2p_l1060_b52a25be5c_0, local_t2p_l1061_5e89641294_1, local_t2p_l1062_6b4fc901c6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1062_6b4fc901c6_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("id_7511")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1062_6b4fc901c6_2.get()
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
                value_12 = local_t2p_l1062_6b4fc901c6_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1060_b52a25be5c_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1061_5e89641294_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_7410_752_1cb80e254c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_7410_752_1cb80e254c, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_7410_752_1cb80e254c), (state, capture0, capture1,))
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

_linked_fn_boot_1_script_src_mjs_t2p_method_7759____5aae96681f = False
def fn_boot_1_script_src_mjs_t2p_method_7759____5aae96681f(state, local_t2p_l1286_6858a65314_0, local_t2p_l1287_6c91ae2312_1, local_t2p_l1288_bb17b16ab2_2, local_t2p_l1289_4acf7b4858_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_7759____5aae96681f"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_7759____5aae96681f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_8312887ac02f, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f68633390839, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_7759____5aae96681f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_method_7759____5aae96681f = True
    with state._heap.frame(state, (local_t2p_l1286_6858a65314_0, local_t2p_l1287_6c91ae2312_1, local_t2p_l1288_bb17b16ab2_2, local_t2p_l1289_4acf7b4858_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("controller")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1290_1f4f246d68_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1290_1f4f246d68_7)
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
                value_9 = _Cell("signal")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1291_6c83bfb5c3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1291_6c83bfb5c3_11)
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
                value_13 = _Cell("acquired")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1292_b7f473c893_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1292_b7f473c893_15)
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
                value_17 = _Cell("ready")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l1293_d1227a5353_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1293_d1227a5353_19)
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
                value_21 = _Cell("close")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l1294_54ab7f0ac5_23 = value_23
                _roots.scopes[-1].append(local_t2p_l1294_54ab7f0ac5_23)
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
                value_25 = _Cell("frame")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l1295_bfe53dcffb_27 = value_27
                _roots.scopes[-1].append(local_t2p_l1295_bfe53dcffb_27)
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
                value_29 = local_t2p_l1290_1f4f246d68_7
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("AbortController")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    try:
                        value_35 = _Vector([], 0)
                        local_t2p_l1296_9c730cf0af_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l1296_9c730cf0af_35)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_34, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_41)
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
                value_43 = local_t2p_l1290_1f4f246d68_7
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsDestructurable_395932___4a7d06e0ff(state, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l1297_92a6578337_47 = value_47
                _roots.scopes[-1].append(local_t2p_l1297_92a6578337_47)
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
                value_49 = local_t2p_l1291_6c83bfb5c3_11
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l1297_92a6578337_47
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("signal")
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_55)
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
                value_57 = local_t2p_l1292_b7f473c893_15
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                with _roots.heap.scope_context:
                    try:
                        value_59 = local_t2p_l1288_bb17b16ab2_2.get()
                        local_t2p_l1298_908198bfe8_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1298_908198bfe8_59)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1298_908198bfe8_59
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = "create"
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l1299_edf5fcfe9a_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l1299_edf5fcfe9a_66)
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
                        value_68 = local_t2p_l1298_908198bfe8_59
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l1299_edf5fcfe9a_66
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l1300_e1827f414e_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l1300_e1827f414e_72)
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
                    value_74 = local_t2p_l1300_e1827f414e_72
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1298_908198bfe8_59
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l1299_edf5fcfe9a_66
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_80 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_80)
                                    local_t2p_l1301_92099740ff_80 = value_80
                                    _roots.scopes[-1].append(local_t2p_l1301_92099740ff_80)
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
                                    value_82 = local_t2p_l1301_92099740ff_80
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("id")
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l1289_4acf7b4858_3.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_83, value_84, value_86)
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
                                    value_88 = local_t2p_l1301_92099740ff_80
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell("signal")
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = local_t2p_l1291_6c83bfb5c3_11
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_89, value_90, value_94)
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
                                value_96 = local_t2p_l1301_92099740ff_80
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _roots.keep(_Vector([value_98], 1))
                            local_t2p_l1302_fa0bc6be84_99 = _roots.bind(_Cell(value_99))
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
                        value_101 = _roots.keep(local_t2p_l1302_fa0bc6be84_99)
                        value_102 = value_101
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_106)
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
                value_108 = local_t2p_l1293_d1227a5353_19
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l1292_b7f473c893_15
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                        _stmt_stack[-1].append(value_112)
                        local_t2p_l1303_885e366366_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l1303_885e366366_112)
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
                        value_114 = local_t2p_l1303_885e366366_112
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = "then"
                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_115, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l1304_72c49bd72d_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l1304_72c49bd72d_119)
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
                        value_121 = local_t2p_l1303_885e366366_112
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l1304_72c49bd72d_119
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_122, value_124)
                        _stmt_stack[-1].append(value_125)
                        local_t2p_l1305_e2e8581b30_125 = value_125
                        _roots.scopes[-1].append(local_t2p_l1305_e2e8581b30_125)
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
                    value_127 = local_t2p_l1305_e2e8581b30_125
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = local_t2p_l1303_885e366366_112
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = local_t2p_l1304_72c49bd72d_119
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_133 = _Cell("")
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(1.0)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l1288_bb17b16ab2_2.get()
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = local_t2p_l1291_6c83bfb5c3_11
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = local_t2p_l1286_6858a65314_0.get()
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            def value_141(capture0, capture1, capture2):
                                def invoke(argument3, argument4):
                                    return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_arrow_78_5db1ab8a56(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_142 = capture0.get()
                                    value_143 = _storage._copy_e18b50ad06c684(value_142, True)
                                    value_144 = _Cell(value_143)
                                    value_145 = capture1.get()
                                    value_146 = _Cell(value_145)
                                    value_147 = capture2.get()
                                    value_148 = _Cell(value_147)
                                    return value_141(value_144, value_146, value_148)
                                return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_arrow_78_5db1ab8a56, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_arrow_78_5db1ab8a56), (state, capture0, capture1, capture2,))
                            value_149 = _roots.keep(value_141(value_136, value_138, value_140))
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_133, value_134, value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = _roots.keep(_Vector([value_152], 1))
                            local_t2p_l1306_3a991e7162_153 = _roots.bind(_Cell(value_153))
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
                        value_155 = _roots.keep(local_t2p_l1306_3a991e7162_153)
                        value_156 = value_155
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_128, value_130, value_132, value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = value_158
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_160)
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
                value_162 = local_t2p_l1294_54ab7f0ac5_23
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell("close")
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(0.0)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("()=>{controller.abort(new Error(`client-modules: package iframe closed`));const disposal=acquired.then(realm=>realm.dispose(),()=>{});this.disposals.add(disposal);disposal.then(()=>{this.disposals.delete(disposal)},error=>{console.error(`client-modules: could not dispose isolated Realm ${id}`,error)})}")
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(False)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(True)
                _stmt_stack[-1].append(value_168)
                value_169 = local_t2p_l1286_6858a65314_0.get()
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = local_t2p_l1288_bb17b16ab2_2.get()
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = local_t2p_l1289_4acf7b4858_3.get()
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = local_t2p_l1290_1f4f246d68_7
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = local_t2p_l1292_b7f473c893_15
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                def value_179(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_8019____d36ef506c6(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_180 = capture0.get()
                        value_181 = _Cell(value_180)
                        value_182 = capture1.get()
                        value_183 = _storage._copy_e18b50ad06c684(value_182, True)
                        value_184 = _Cell(value_183)
                        value_185 = capture2.get()
                        value_186 = _storage._copy_e18b50ad06c684(value_185, True)
                        value_187 = _Cell(value_186)
                        value_188 = capture3.get()
                        value_189 = _Cell(value_188)
                        value_190 = capture4.get()
                        value_191 = _Cell(value_190)
                        return value_179(value_181, value_184, value_187, value_189, value_191)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_8019____d36ef506c6, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_8019____d36ef506c6), (state, capture0, capture1, capture2, capture3, capture4,))
                value_192 = _roots.keep(value_179(value_170, value_172, value_174, value_176, value_178))
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_164, value_165, value_166, value_167, value_168, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_163, value_195)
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
                value_197 = local_t2p_l1295_bfe53dcffb_27
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_199 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_199)
                        local_t2p_l1307_19d812566a_199 = value_199
                        _roots.scopes[-1].append(local_t2p_l1307_19d812566a_199)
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
                        value_201 = local_t2p_l1307_19d812566a_199
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell("ready")
                        _stmt_stack[-1].append(value_203)
                        value_204 = local_t2p_l1293_d1227a5353_19
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_202, value_203, value_207)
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
                        value_209 = local_t2p_l1307_19d812566a_199
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell("close")
                        _stmt_stack[-1].append(value_211)
                        value_212 = local_t2p_l1294_54ab7f0ac5_23
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_210, value_211, value_215)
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
                    value_217 = local_t2p_l1307_19d812566a_199
                    value_218 = value_217
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_198, value_219)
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
                        value_221 = local_t2p_l1288_bb17b16ab2_2.get()
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell("places")
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        local_t2p_l1308_189a6aafe6_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l1308_189a6aafe6_224)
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
                        value_226 = local_t2p_l1308_189a6aafe6_224
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = "set"
                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_227, value_230)
                        _stmt_stack[-1].append(value_231)
                        local_t2p_l1309_270e541cf8_231 = value_231
                        _roots.scopes[-1].append(local_t2p_l1309_270e541cf8_231)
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
                        value_233 = local_t2p_l1308_189a6aafe6_224
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = local_t2p_l1309_270e541cf8_231
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_234, value_236)
                        _stmt_stack[-1].append(value_237)
                        local_t2p_l1310_3613d8cd44_237 = value_237
                        _roots.scopes[-1].append(local_t2p_l1310_3613d8cd44_237)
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
                    value_239 = local_t2p_l1310_3613d8cd44_237
                    value_240 = _Cell(value_239)
                    _stmt_stack[-1].append(value_240)
                    value_241 = local_t2p_l1308_189a6aafe6_224
                    value_242 = _Cell(value_241)
                    _stmt_stack[-1].append(value_242)
                    value_243 = local_t2p_l1309_270e541cf8_231
                    value_244 = _Cell(value_243)
                    _stmt_stack[-1].append(value_244)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_245 = local_t2p_l1289_4acf7b4858_3.get()
                            _stmt_stack[-1].append(value_245)
                            value_246 = _Cell(value_245)
                            _stmt_stack[-1].append(value_246)
                            value_247 = local_t2p_l1295_bfe53dcffb_27
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = _roots.keep(_Vector([value_246, value_250], 2))
                            local_t2p_l1311_97e8d11cca_251 = _roots.bind(_Cell(value_251))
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
                        value_253 = _roots.keep(local_t2p_l1311_97e8d11cca_251)
                        value_254 = value_253
                    value_255 = _Cell(value_254)
                    _stmt_stack[-1].append(value_255)
                    value_256 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_240, value_242, value_244, value_255)
                    _stmt_stack[-1].append(value_256)
                    value_257 = value_256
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
                        value_258 = local_t2p_l1293_d1227a5353_19
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259)
                        _stmt_stack[-1].append(value_260)
                        local_t2p_l1312_27ee713011_260 = value_260
                        _roots.scopes[-1].append(local_t2p_l1312_27ee713011_260)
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
                        value_262 = local_t2p_l1312_27ee713011_260
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = "catch"
                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_263, value_266)
                        _stmt_stack[-1].append(value_267)
                        local_t2p_l1313_2e9ecc8816_267 = value_267
                        _roots.scopes[-1].append(local_t2p_l1313_2e9ecc8816_267)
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
                        value_269 = local_t2p_l1312_27ee713011_260
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = local_t2p_l1313_2e9ecc8816_267
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_270, value_272)
                        _stmt_stack[-1].append(value_273)
                        local_t2p_l1314_037bf3f312_273 = value_273
                        _roots.scopes[-1].append(local_t2p_l1314_037bf3f312_273)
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
                    value_275 = local_t2p_l1314_037bf3f312_273
                    value_276 = _Cell(value_275)
                    _stmt_stack[-1].append(value_276)
                    value_277 = local_t2p_l1312_27ee713011_260
                    value_278 = _Cell(value_277)
                    _stmt_stack[-1].append(value_278)
                    value_279 = local_t2p_l1313_2e9ecc8816_267
                    value_280 = _Cell(value_279)
                    _stmt_stack[-1].append(value_280)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_281 = _Cell("")
                            _stmt_stack[-1].append(value_281)
                            value_282 = _Cell(0.0)
                            _stmt_stack[-1].append(value_282)
                            value_283 = _Cell("()=>{if(this.places.get(id)!==frame)return;this.places.set(id,`iframe`);close()}")
                            _stmt_stack[-1].append(value_283)
                            value_284 = _Cell(False)
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(True)
                            _stmt_stack[-1].append(value_285)
                            value_286 = local_t2p_l1286_6858a65314_0.get()
                            _stmt_stack[-1].append(value_286)
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = local_t2p_l1288_bb17b16ab2_2.get()
                            _stmt_stack[-1].append(value_288)
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = local_t2p_l1289_4acf7b4858_3.get()
                            _stmt_stack[-1].append(value_290)
                            value_291 = _Cell(value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = local_t2p_l1294_54ab7f0ac5_23
                            value_293 = _Cell(value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = local_t2p_l1295_bfe53dcffb_27
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            def value_296(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5, argument6, argument7, argument8):
                                    return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_8387____d24954679b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                def clone():
                                    value_297 = capture0.get()
                                    value_298 = _Cell(value_297)
                                    value_299 = capture1.get()
                                    value_300 = _storage._copy_e18b50ad06c684(value_299, True)
                                    value_301 = _Cell(value_300)
                                    value_302 = capture2.get()
                                    value_303 = _storage._copy_e18b50ad06c684(value_302, True)
                                    value_304 = _Cell(value_303)
                                    value_305 = capture3.get()
                                    value_306 = _Cell(value_305)
                                    value_307 = capture4.get()
                                    value_308 = _Cell(value_307)
                                    return value_296(value_298, value_301, value_304, value_306, value_308)
                                return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_8387____d24954679b, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_8387____d24954679b), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_309 = _roots.keep(value_296(value_287, value_289, value_291, value_293, value_295))
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_281, value_282, value_283, value_284, value_285, value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = _Cell(value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = _roots.keep(_Vector([value_312], 1))
                            local_t2p_l1315_6d85839cc5_313 = _roots.bind(_Cell(value_313))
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
                        value_315 = _roots.keep(local_t2p_l1315_6d85839cc5_313)
                        value_316 = value_315
                    value_317 = _Cell(value_316)
                    _stmt_stack[-1].append(value_317)
                    value_318 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_276, value_278, value_280, value_317)
                    _stmt_stack[-1].append(value_318)
                    value_319 = value_318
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
                value_320 = local_t2p_l1295_bfe53dcffb_27
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321)
                _stmt_stack[-1].append(value_322)
                _roots.operands[0].append(value_322)
                return value_322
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
                value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_323)
                return value_323
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_12159____748ff6e764 = False
def fn_boot_1_script_src_mjs_t2p_fn_12159____748ff6e764(state, local_t2p_l2001_7ef093e21e_0, local_t2p_l2002_46b133a14b_1, local_t2p_l2003_7af383778a_2, local_t2p_l2004_c38ca3cb0f_3, local_t2p_l2005_5e6587bdf0_4, local_t2p_l2006_4eeafad773_5, local_t2p_l2007_8fcd3faea7_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_12159____748ff6e764"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_12159____748ff6e764, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_12159____748ff6e764:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_12159____748ff6e764 = True
    with state._heap.frame(state, (local_t2p_l2001_7ef093e21e_0, local_t2p_l2002_46b133a14b_1, local_t2p_l2003_7af383778a_2, local_t2p_l2004_c38ca3cb0f_3, local_t2p_l2005_5e6587bdf0_4, local_t2p_l2006_4eeafad773_5, local_t2p_l2007_8fcd3faea7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2007_8fcd3faea7_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_9)
                        value_11 = value_10
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "string"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_13, value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2008_5f870fe065_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2008_5f870fe065_19)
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
                    value_21 = local_t2p_l2008_5f870fe065_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                    if value_23:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_25 = _Cell("Object")
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(True)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_25, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l2009_f670b30780_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l2009_f670b30780_27)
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
                                value_29 = local_t2p_l2009_f670b30780_27
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = "hasOwn"
                                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_30, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l2010_212b194a15_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l2010_212b194a15_34)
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
                                value_36 = local_t2p_l2009_f670b30780_27
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l2010_212b194a15_34
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_37, value_39)
                                _stmt_stack[-1].append(value_40)
                                local_t2p_l2011_a12269e2a2_40 = value_40
                                _roots.scopes[-1].append(local_t2p_l2011_a12269e2a2_40)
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
                            value_42 = local_t2p_l2011_a12269e2a2_40
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l2009_f670b30780_27
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l2010_212b194a15_34
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l2002_46b133a14b_1.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell("values")
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l2007_8fcd3faea7_6.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _roots.keep(_Vector([value_52, value_54], 2))
                                    local_t2p_l2012_bae27620fb_55 = _roots.bind(_Cell(value_55))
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
                                value_57 = _roots.keep(local_t2p_l2012_bae27620fb_55)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_43, value_45, value_47, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        value_24 = value_61
                    else:
                        value_62 = local_t2p_l2008_5f870fe065_19
                        value_24 = value_62
                    value_63 = _roots.keep(value_24)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                if value_65:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_67)
                            local_t2p_l2013_55024c2d40_67 = value_67
                            _roots.scopes[-1].append(local_t2p_l2013_55024c2d40_67)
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
                            value_69 = local_t2p_l2013_55024c2d40_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell("configurable")
                            _stmt_stack[-1].append(value_71)
                            value_72 = True
                            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_74)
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
                            value_76 = local_t2p_l2013_55024c2d40_67
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell("enumerable")
                            _stmt_stack[-1].append(value_78)
                            value_79 = True
                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_81)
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
                            value_83 = local_t2p_l2013_55024c2d40_67
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell("value")
                            _stmt_stack[-1].append(value_85)
                            with _roots.heap.scope_context:
                                try:
                                    value_86 = local_t2p_l2002_46b133a14b_1.get()
                                    local_t2p_l2014_0259681da8_86 = value_86
                                    _roots.scopes[-1].append(local_t2p_l2014_0259681da8_86)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l2014_0259681da8_86
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = "ref"
                                    value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_89, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l2015_5f0ad967f0_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l2015_5f0ad967f0_93)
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
                                    value_95 = local_t2p_l2014_0259681da8_86
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l2015_5f0ad967f0_93
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_96, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    local_t2p_l2016_ca709060e8_99 = value_99
                                    _roots.scopes[-1].append(local_t2p_l2016_ca709060e8_99)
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
                                value_101 = local_t2p_l2016_ca709060e8_99
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = local_t2p_l2014_0259681da8_86
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = local_t2p_l2015_5f0ad967f0_93
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                with _roots.heap.scope_context:
                                    try:
                                        value_107 = local_t2p_l2007_8fcd3faea7_6.get()
                                        value_108 = _Cell(value_107)
                                        value_109 = _Vector([value_108], 1)
                                        local_t2p_l2017_f3861869a8_109 = _roots.bind(_Cell(value_109))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_111 = _roots.keep(local_t2p_l2017_f3861869a8_109)
                                    value_112 = value_111
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_102, value_104, value_106, value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = value_114
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_84, value_85, value_116)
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
                        value_118 = local_t2p_l2013_55024c2d40_67
                        value_119 = value_118
                    value_66 = value_119
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_120 = 0.0
                            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_120,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_122)
                        value_123 = value_122
                    value_66 = value_123
                _roots.operands[0].append(value_66)
                return value_66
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

_linked_fn_boot_1_script_src_mjs_t2p_call_15151____7c98b6556d = False
def fn_boot_1_script_src_mjs_t2p_call_15151____7c98b6556d(state, local_t2p_l2336_749f3353a0_0, local_t2p_l2337_9ad04fbb3f_1, local_t2p_l2338_8fc45c7d22_2, local_t2p_l2339_171167be62_3, local_t2p_l2340_8fa05b7b78_4, local_t2p_l2341_083491e715_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_15151____7c98b6556d"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_15151____7c98b6556d, unit_37e901b13eb8
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_15151____7c98b6556d:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        _linked_fn_boot_1_script_src_mjs_t2p_call_15151____7c98b6556d = True
    with state._heap.frame(state, (local_t2p_l2336_749f3353a0_0, local_t2p_l2337_9ad04fbb3f_1, local_t2p_l2338_8fc45c7d22_2, local_t2p_l2339_171167be62_3, local_t2p_l2340_8fa05b7b78_4, local_t2p_l2341_083491e715_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2336_749f3353a0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2337_9ad04fbb3f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2341_083491e715_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2338_8fc45c7d22_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2339_171167be62_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_fn_15151____c0987a4e4d(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_daddde9cd4 = False
def fn_boot_1_script_src_mjs_t2p_async_15275_15_daddde9cd4(state, local_t2p_l2528_f74761ad30_0, local_t2p_l2529_a37789ac0e_1, local_t2p_l2530_56ff12cf1a_2, local_t2p_l2531_6034daefbf_3, local_t2p_l2532_1399c4c736_4, local_t2p_l2533_5b7605ef2d_5) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15275_15_daddde9cd4"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_daddde9cd4, unit_37e901b13eb8, unit_4d89f1d7a209, unit_8312887ac02f, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_daddde9cd4:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_daddde9cd4 = True
    with state._heap.frame(state, (local_t2p_l2528_f74761ad30_0, local_t2p_l2529_a37789ac0e_1, local_t2p_l2530_56ff12cf1a_2, local_t2p_l2531_6034daefbf_3, local_t2p_l2532_1399c4c736_4, local_t2p_l2533_5b7605ef2d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2533_5b7605ef2d_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l2531_6034daefbf_3.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("modules")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l2534_59802df045_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2534_59802df045_12)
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
                        value_14 = local_t2p_l2534_59802df045_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "some"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2535_f6d4c1648e_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2535_f6d4c1648e_19)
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
                        value_21 = local_t2p_l2534_59802df045_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2535_f6d4c1648e_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l2536_8bc1e3e160_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2536_8bc1e3e160_25)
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
                    value_27 = local_t2p_l2536_8bc1e3e160_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2534_59802df045_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l2535_f6d4c1648e_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = _Cell("")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(1.0)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("row=>row.isolation.script")
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(True)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l2532_1399c4c736_4.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            def value_40(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_15414____a2fa2d9104(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_41 = capture0.get()
                                    value_42 = _Cell(value_41)
                                    return value_40(value_42)
                                return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_15414____a2fa2d9104, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_15414____a2fa2d9104), (state, capture0,))
                            value_43 = _roots.keep(value_40(value_39))
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_33, value_34, value_35, value_36, value_37, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _roots.keep(_Vector([value_46], 1))
                            local_t2p_l2537_b88b4154ab_47 = _roots.bind(_Cell(value_47))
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
                        value_49 = _roots.keep(local_t2p_l2537_b88b4154ab_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_54)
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
                value_56 = local_t2p_l2533_5b7605ef2d_5.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l2528_f74761ad30_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l2529_a37789ac0e_1.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l2530_56ff12cf1a_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2531_6034daefbf_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l2532_1399c4c736_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_15275_15_02170dbcc7(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture2.get()
                        value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                        value_76 = _Cell(value_75)
                        value_77 = capture3.get()
                        value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                        value_79 = _Cell(value_78)
                        value_80 = capture4.get()
                        value_81 = _Cell(value_80)
                        return value_68(value_71, value_73, value_76, value_79, value_81)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_15275_15_02170dbcc7, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_15275_15_02170dbcc7), (state, capture0, capture1, capture2, capture3, capture4,))
                value_82 = _roots.keep(value_68(value_59, value_61, value_63, value_65, value_67))
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_83)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_15347____385a9fa7db = False
def fn_boot_1_script_src_mjs_t2p_fn_15347____385a9fa7db(state, local_t2p_l2552_532de5ce98_0, local_t2p_l2553_eb9a87f8f5_1, local_t2p_l2554_6908a723ec_2, local_t2p_l2555_01ba3e12d7_3, local_t2p_l2556_2afbeb431a_4, local_t2p_l2557_445ce459ce_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_15347____385a9fa7db"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_15347____385a9fa7db, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_15347____385a9fa7db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_15347____385a9fa7db = True
    with state._heap.frame(state, (local_t2p_l2552_532de5ce98_0, local_t2p_l2553_eb9a87f8f5_1, local_t2p_l2554_6908a723ec_2, local_t2p_l2555_01ba3e12d7_3, local_t2p_l2556_2afbeb431a_4, local_t2p_l2557_445ce459ce_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2553_eb9a87f8f5_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("ctx")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("logger")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2558_a8d147778b_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2558_a8d147778b_13)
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
                        value_15 = local_t2p_l2558_a8d147778b_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "error"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l2559_02f5992d46_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l2559_02f5992d46_20)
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
                        value_22 = local_t2p_l2558_a8d147778b_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l2559_02f5992d46_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l2560_5c25be2b10_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l2560_5c25be2b10_26)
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
                    value_28 = local_t2p_l2560_5c25be2b10_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2558_a8d147778b_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l2559_02f5992d46_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l2557_445ce459ce_5.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_35], 1)
                            local_t2p_l2561_a57989ca00_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l2561_a57989ca00_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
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
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_43)
                return value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_15298_15_c536f29a24 = False
def fn_boot_1_script_src_mjs_t2p_async_15298_15_c536f29a24(state, local_t2p_l2588_fa62c119a8_0, local_t2p_l2589_df2f43f6e6_1, local_t2p_l2590_bb4a26d32c_2, local_t2p_l2591_aaceddaff7_3) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15298_15_c536f29a24"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15298_15_c536f29a24, unit_232313f05355, unit_75a536f41d06, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15298_15_c536f29a24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_15298_15_c536f29a24 = True
    with state._heap.frame(state, (local_t2p_l2588_fa62c119a8_0, local_t2p_l2589_df2f43f6e6_1, local_t2p_l2590_bb4a26d32c_2, local_t2p_l2591_aaceddaff7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2591_aaceddaff7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2592_7f88551ed6_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2592_7f88551ed6_9)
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
                value_11 = local_t2p_l2591_aaceddaff7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("@t2:async:15304:15308:excludedKeys")
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2592_7f88551ed6_9
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_12, value_13, value_15)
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
                value_17 = local_t2p_l2591_aaceddaff7_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2591_aaceddaff7_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("@t2:async:15304:15308:objectPattern")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2592_7f88551ed6_9
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_18, value_27)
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
                value_29 = local_t2p_l2591_aaceddaff7_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2588_fa62c119a8_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l2589_df2f43f6e6_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l2590_bb4a26d32c_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                def value_37(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_15298_15_8ee3e359a9(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture1.get()
                        value_42 = _storage._copy_e18b50ad06c684(value_41, True)
                        value_43 = _Cell(value_42)
                        value_44 = capture2.get()
                        value_45 = _Cell(value_44)
                        return value_37(value_40, value_43, value_45)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_15298_15_8ee3e359a9, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_15298_15_8ee3e359a9), (state, capture0, capture1, capture2,))
                value_46 = _roots.keep(value_37(value_32, value_34, value_36))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_47)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_d0b5873c49 = False
def fn_boot_1_script_src_mjs_t2p_async_16394_16_d0b5873c49(state, local_t2p_l2848_528ff7f745_0, local_t2p_l2849_08d6962231_1, local_t2p_l2850_d0c9530586_2, local_t2p_l2851_bdb525e834_3, local_t2p_l2852_530140f03a_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16394_16_d0b5873c49"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_d0b5873c49, unit_35b2ee1751ba, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_d0b5873c49:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_d0b5873c49 = True
    with state._heap.frame(state, (local_t2p_l2848_528ff7f745_0, local_t2p_l2849_08d6962231_1, local_t2p_l2850_d0c9530586_2, local_t2p_l2851_bdb525e834_3, local_t2p_l2852_530140f03a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2852_530140f03a_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2852_530140f03a_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l2853_07ca7b0b3b_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2853_07ca7b0b3b_10)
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
                        value_12 = local_t2p_l2853_07ca7b0b3b_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "replace"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2854_057b14c808_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2854_057b14c808_17)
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
                        value_19 = local_t2p_l2853_07ca7b0b3b_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2854_057b14c808_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2855_6f52219a3d_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2855_6f52219a3d_23)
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
                    value_25 = local_t2p_l2855_6f52219a3d_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2853_07ca7b0b3b_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2854_057b14c808_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l2852_530140f03a_4.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("entry_16509")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l2849_08d6962231_1.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l2850_d0c9530586_2.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l2852_530140f03a_4.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("generation")
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _roots.keep(_Vector([value_35, value_37, value_39, value_46], 4))
                            local_t2p_l2856_5d0ed34e59_47 = _roots.bind(_Cell(value_47))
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
                        value_49 = _roots.keep(local_t2p_l2856_5d0ed34e59_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_54)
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
                value_56 = local_t2p_l2852_530140f03a_4.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l2848_528ff7f745_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l2849_08d6962231_1.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l2850_d0c9530586_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2851_bdb525e834_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_16394_16_2b70c8e78d(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _storage._copy_e18b50ad06c684(value_67, True)
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                        value_72 = _Cell(value_71)
                        value_73 = capture2.get()
                        value_74 = _storage._copy_e18b50ad06c684(value_73, True)
                        value_75 = _Cell(value_74)
                        value_76 = capture3.get()
                        value_77 = _Cell(value_76)
                        return value_66(value_69, value_72, value_75, value_77)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_16394_16_2b70c8e78d, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_16394_16_2b70c8e78d), (state, capture0, capture1, capture2, capture3,))
                value_78 = _roots.keep(value_66(value_59, value_61, value_63, value_65))
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_79)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_3b0a15570b = False
def fn_boot_1_script_src_mjs_t2p_async_16394_16_3b0a15570b(state, local_t2p_l2869_ddd0305f97_0, local_t2p_l2870_2aee5315ee_1, local_t2p_l2871_691a6d4acb_2, local_t2p_l2872_70ca752c9f_3, local_t2p_l2873_c16f6eaadb_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16394_16_3b0a15570b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_3b0a15570b, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eded15fa1b8d, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_3b0a15570b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_3b0a15570b = True
    with state._heap.frame(state, (local_t2p_l2869_ddd0305f97_0, local_t2p_l2870_2aee5315ee_1, local_t2p_l2871_691a6d4acb_2, local_t2p_l2872_70ca752c9f_3, local_t2p_l2873_c16f6eaadb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2873_c16f6eaadb_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l2874_8fdb0a19c9_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l2874_8fdb0a19c9_8)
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
                        value_10 = local_t2p_l2874_8fdb0a19c9_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "publish"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l2875_fa6bfcd261_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l2875_fa6bfcd261_15)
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
                        value_17 = local_t2p_l2874_8fdb0a19c9_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l2875_fa6bfcd261_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l2876_52add3e195_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l2876_52add3e195_21)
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
                    value_23 = local_t2p_l2876_52add3e195_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2874_8fdb0a19c9_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2875_fa6bfcd261_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2877_b1b7ff14a7_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2877_b1b7ff14a7_29)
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
                                    value_31 = local_t2p_l2877_b1b7ff14a7_29
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell("syncing")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = True
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_32, value_33, value_36)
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
                                with _roots.heap.statement_context:
                                    value_38 = local_t2p_l2877_b1b7ff14a7_29
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell("failures")
                                    _stmt_stack[-1].append(value_40)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_41 = local_t2p_l2873_c16f6eaadb_4.get()
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell("snapshot")
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell("failures")
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            local_t2p_l2878_02cfe5e390_49 = value_49
                                            _roots.scopes[-1].append(local_t2p_l2878_02cfe5e390_49)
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
                                            value_51 = local_t2p_l2878_02cfe5e390_49
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = "filter"
                                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                                            _stmt_stack[-1].append(value_56)
                                            local_t2p_l2879_a3a324f11c_56 = value_56
                                            _roots.scopes[-1].append(local_t2p_l2879_a3a324f11c_56)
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
                                            value_58 = local_t2p_l2878_02cfe5e390_49
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = local_t2p_l2879_a3a324f11c_56
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                                            _stmt_stack[-1].append(value_62)
                                            local_t2p_l2880_e3fd7a56c0_62 = value_62
                                            _roots.scopes[-1].append(local_t2p_l2880_e3fd7a56c0_62)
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
                                        value_64 = local_t2p_l2880_e3fd7a56c0_62
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l2878_02cfe5e390_49
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l2879_a3a324f11c_56
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        def value_70():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_71 = _Cell("")
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell("failure=>failure.id!==id")
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell(False)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = _Cell(True)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = local_t2p_l2872_70ca752c9f_3.get()
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = _Cell(value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = local_t2p_l2870_2aee5315ee_1.get()
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    def value_80(capture0, capture1):
                                                        def invoke(argument2, argument3, argument4, argument5):
                                                            return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_16745____9beef60acb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                        def clone():
                                                            value_81 = capture0.get()
                                                            value_82 = _Cell(value_81)
                                                            value_83 = capture1.get()
                                                            value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                                                            value_85 = _Cell(value_84)
                                                            return value_80(value_82, value_85)
                                                        return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_16745____9beef60acb, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_16745____9beef60acb), (state, capture0, capture1,))
                                                    value_86 = _roots.keep(value_80(value_77, value_79))
                                                    value_87 = _Cell(value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_71, value_72, value_73, value_74, value_75, value_87)
                                                    _stmt_stack[-1].append(value_88)
                                                    value_89 = _Cell(value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = _roots.keep(_Vector([value_89], 1))
                                                    local_t2p_l2881_34a726802b_90 = _roots.bind(_Cell(value_90))
                                                value_92 = _roots.keep(local_t2p_l2881_34a726802b_90)
                                                value_93 = value_92
                                            return value_93
                                        value_94 = _roots.keep(value_70())
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = value_96
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_39, value_40, value_98)
                                value_100 = local_t2p_l2877_b1b7ff14a7_29
                                value_101 = value_100
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _roots.keep(_Vector([value_102], 1))
                            local_t2p_l2882_d7691964a6_103 = _roots.bind(_Cell(value_103))
                        value_105 = _roots.keep(local_t2p_l2882_d7691964a6_103)
                        value_106 = value_105
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = value_108
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l2873_c16f6eaadb_4.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l2869_ddd0305f97_0.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l2870_2aee5315ee_1.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l2871_691a6d4acb_2.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l2872_70ca752c9f_3.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                def value_120(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return fn_boot_1_script_src_mjs_t2p_async_16394_16_d0b5873c49(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_121 = capture0.get()
                        value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                        value_123 = _Cell(value_122)
                        value_124 = capture1.get()
                        value_125 = _storage._copy_e18b50ad06c684(value_124, True)
                        value_126 = _Cell(value_125)
                        value_127 = capture2.get()
                        value_128 = _storage._copy_e18b50ad06c684(value_127, True)
                        value_129 = _Cell(value_128)
                        value_130 = capture3.get()
                        value_131 = _Cell(value_130)
                        return value_120(value_123, value_126, value_129, value_131)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_16394_16_d0b5873c49, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_16394_16_d0b5873c49), (state, capture0, capture1, capture2, capture3,))
                value_132 = _roots.keep(value_120(value_113, value_115, value_117, value_119))
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_111, value_133)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_16444____0c0c066617 = False
def fn_boot_1_script_src_mjs_t2p_call_16444____0c0c066617(state, local_t2p_l2986_928f54bfa2_0, local_t2p_l2987_500d4e8520_1, local_t2p_l2988_e06f566516_2, local_t2p_l2989_ac45644fe9_3, local_t2p_l2990_f665050296_4, local_t2p_l2991_8388de3926_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_16444____0c0c066617"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_16444____0c0c066617, unit_37e901b13eb8, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_16444____0c0c066617:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_16444____0c0c066617 = True
    with state._heap.frame(state, (local_t2p_l2986_928f54bfa2_0, local_t2p_l2987_500d4e8520_1, local_t2p_l2988_e06f566516_2, local_t2p_l2989_ac45644fe9_3, local_t2p_l2990_f665050296_4, local_t2p_l2991_8388de3926_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2986_928f54bfa2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2987_500d4e8520_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2991_8388de3926_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2988_e06f566516_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2989_ac45644fe9_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2991_8388de3926_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_fn_16444____69c759b108(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_boot_1_script_src_mjs_t2p_method_16889___348c25e251 = False
def fn_boot_1_script_src_mjs_t2p_method_16889___348c25e251(state, local_t2p_l3059_e17b1495a5_0, local_t2p_l3060_d7dffe13b2_1, local_t2p_l3061_cc8022d6d4_2, local_t2p_l3062_fcd4418959_3, local_t2p_l3063_448bf3ad9f_4, local_t2p_l3064_873c5c774d_5, local_t2p_l3065_4cc9e4b2f3_6, local_t2p_l3066_e09aba16e3_7, local_t2p_l3067_6697fd0620_8, local_t2p_l3068_29f7341b4e_9, local_t2p_l3069_82e2dd8596_10, local_t2p_l3070_3c97677913_11, local_t2p_l3071_13aeff033f_12, local_t2p_l3072_0e774b8190_13):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_16889___348c25e251"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_16889___348c25e251, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_16889___348c25e251:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_method_16889___348c25e251 = True
    with state._heap.frame(state, (local_t2p_l3059_e17b1495a5_0, local_t2p_l3060_d7dffe13b2_1, local_t2p_l3061_cc8022d6d4_2, local_t2p_l3062_fcd4418959_3, local_t2p_l3063_448bf3ad9f_4, local_t2p_l3064_873c5c774d_5, local_t2p_l3065_4cc9e4b2f3_6, local_t2p_l3066_e09aba16e3_7, local_t2p_l3067_6697fd0620_8, local_t2p_l3068_29f7341b4e_9, local_t2p_l3069_82e2dd8596_10, local_t2p_l3070_3c97677913_11, local_t2p_l3071_13aeff033f_12, local_t2p_l3072_0e774b8190_13,)) as _roots:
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
                                value_15 = local_t2p_l3071_13aeff033f_12.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell("synced")
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l3073_c6859974d5_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l3073_c6859974d5_18)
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
                                value_20 = local_t2p_l3073_c6859974d5_18
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = "get"
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l3074_088d5522ce_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l3074_088d5522ce_25)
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
                                value_27 = local_t2p_l3073_c6859974d5_18
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l3074_088d5522ce_25
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l3075_6087d86eba_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l3075_6087d86eba_31)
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
                            value_33 = local_t2p_l3075_6087d86eba_31
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l3073_c6859974d5_18
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l3074_088d5522ce_25
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            with _roots.heap.scope_context:
                                try:
                                    value_39 = local_t2p_l3072_0e774b8190_13.get()
                                    value_40 = _Cell(value_39)
                                    value_41 = _Vector([value_40], 1)
                                    local_t2p_l3076_2d7ffab9e3_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = _roots.keep(local_t2p_l3076_2d7ffab9e3_41)
                                value_44 = value_43
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = value_46
                        local_t2p_l3077_38f4d7bd52_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l3077_38f4d7bd52_47)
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
                    value_49 = local_t2p_l3077_38f4d7bd52_47
                    value_50 = value_49.tag
                    value_51 = value_50 == 0
                    value_52 = value_51
                    if not value_51:
                        value_53 = local_t2p_l3077_38f4d7bd52_47
                        value_54 = value_53.tag
                        value_55 = value_54 == 1
                        value_52 = value_55
                    if value_52:
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_57)
                        value_56 = value_57
                    else:
                        value_58 = local_t2p_l3077_38f4d7bd52_47
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("config")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                        _stmt_stack[-1].append(value_61)
                        value_56 = value_61
                    value_62 = _roots.keep(value_56)
                _roots.operands[0].append(value_62)
                return value_62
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
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_63)
                return value_63
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_method_16969___92a19b10ed = False
def fn_boot_1_script_src_mjs_t2p_method_16969___92a19b10ed(state, local_t2p_l3092_494ca6ec88_0, local_t2p_l3093_cf4d473430_1, local_t2p_l3094_66de9611a2_2, local_t2p_l3095_86cc3503ae_3, local_t2p_l3096_f84b64351e_4, local_t2p_l3097_bc729bb12d_5, local_t2p_l3098_e963d931f1_6, local_t2p_l3099_6e934119fd_7, local_t2p_l3100_8d32b6bfb6_8, local_t2p_l3101_d0e9644744_9, local_t2p_l3102_e6b468c85a_10, local_t2p_l3103_a6426f0e42_11, local_t2p_l3104_9f7f2b62e2_12, local_t2p_l3105_6e629efb99_13):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_16969___92a19b10ed"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_16969___92a19b10ed, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_16969___92a19b10ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_method_16969___92a19b10ed = True
    with state._heap.frame(state, (local_t2p_l3092_494ca6ec88_0, local_t2p_l3093_cf4d473430_1, local_t2p_l3094_66de9611a2_2, local_t2p_l3095_86cc3503ae_3, local_t2p_l3096_f84b64351e_4, local_t2p_l3097_bc729bb12d_5, local_t2p_l3098_e963d931f1_6, local_t2p_l3099_6e934119fd_7, local_t2p_l3100_8d32b6bfb6_8, local_t2p_l3101_d0e9644744_9, local_t2p_l3102_e6b468c85a_10, local_t2p_l3103_a6426f0e42_11, local_t2p_l3104_9f7f2b62e2_12, local_t2p_l3105_6e629efb99_13,)) as _roots:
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
                                value_15 = local_t2p_l3104_9f7f2b62e2_12.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell("synced")
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l3106_0b7e172603_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l3106_0b7e172603_18)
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
                                value_20 = local_t2p_l3106_0b7e172603_18
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = "get"
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l3107_3d5b985799_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l3107_3d5b985799_25)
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
                                value_27 = local_t2p_l3106_0b7e172603_18
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l3107_3d5b985799_25
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l3108_67448000dc_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l3108_67448000dc_31)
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
                            value_33 = local_t2p_l3108_67448000dc_31
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l3106_0b7e172603_18
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l3107_3d5b985799_25
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            with _roots.heap.scope_context:
                                try:
                                    value_39 = local_t2p_l3105_6e629efb99_13.get()
                                    value_40 = _Cell(value_39)
                                    value_41 = _Vector([value_40], 1)
                                    local_t2p_l3109_29bdcc360c_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = _roots.keep(local_t2p_l3109_29bdcc360c_41)
                                value_44 = value_43
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = value_46
                        local_t2p_l3110_03467bd73a_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l3110_03467bd73a_47)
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
                    value_49 = local_t2p_l3110_03467bd73a_47
                    value_50 = value_49.tag
                    value_51 = value_50 == 0
                    value_52 = value_51
                    if not value_51:
                        value_53 = local_t2p_l3110_03467bd73a_47
                        value_54 = value_53.tag
                        value_55 = value_54 == 1
                        value_52 = value_55
                    if value_52:
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_57)
                        value_56 = value_57
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_58 = local_t2p_l3110_03467bd73a_47
                                local_t2p_l3111_24f8cf993e_58 = value_58
                                _roots.scopes[-1].append(local_t2p_l3111_24f8cf993e_58)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l3111_24f8cf993e_58
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = "release"
                                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_61, value_64)
                                _stmt_stack[-1].append(value_65)
                                local_t2p_l3112_0f9e52150b_65 = value_65
                                _roots.scopes[-1].append(local_t2p_l3112_0f9e52150b_65)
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
                                value_67 = local_t2p_l3111_24f8cf993e_58
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = local_t2p_l3112_0f9e52150b_65
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_68, value_70)
                                _stmt_stack[-1].append(value_71)
                                local_t2p_l3113_ef9a7a62f9_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l3113_ef9a7a62f9_71)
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
                            value_73 = local_t2p_l3113_ef9a7a62f9_71
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l3111_24f8cf993e_58
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l3112_0f9e52150b_65
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            with _roots.heap.scope_context:
                                try:
                                    value_79 = _Vector([], 0)
                                    local_t2p_l3114_2b5dd8e47c_79 = _roots.bind(_Cell(value_79))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = _roots.keep(local_t2p_l3114_2b5dd8e47c_79)
                                value_82 = value_81
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_74, value_76, value_78, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = value_84
                        value_56 = value_85
                    value_86 = _roots.keep(value_56)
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
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_87)
                return value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_e351045f78 = False
def fn_boot_1_script_src_mjs_t2p_async_17843_17_e351045f78(state, local_t2p_l3921_6d73e42237_0, local_t2p_l3922_792b88b390_1, local_t2p_l3923_2cd0086d05_2, local_t2p_l3924_56a3c0dc2f_3, local_t2p_l3925_0268c070cf_4, local_t2p_l3926_00f29244ab_5, local_t2p_l3927_6869456310_6, local_t2p_l3928_f2c62d2414_7, local_t2p_l3929_6d9f9ca0a4_8, local_t2p_l3930_34f29d16fc_9, local_t2p_l3931_2e3a9d03d5_10, local_t2p_l3932_31638d19f0_11, local_t2p_l3933_d7cd87e460_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_17_e351045f78"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_e351045f78, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_e351045f78:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_e351045f78 = True
    with state._heap.frame(state, (local_t2p_l3921_6d73e42237_0, local_t2p_l3922_792b88b390_1, local_t2p_l3923_2cd0086d05_2, local_t2p_l3924_56a3c0dc2f_3, local_t2p_l3925_0268c070cf_4, local_t2p_l3926_00f29244ab_5, local_t2p_l3927_6869456310_6, local_t2p_l3928_f2c62d2414_7, local_t2p_l3929_6d9f9ca0a4_8, local_t2p_l3930_34f29d16fc_9, local_t2p_l3931_2e3a9d03d5_10, local_t2p_l3932_31638d19f0_11, local_t2p_l3933_d7cd87e460_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3933_d7cd87e460_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_15, value_17)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_9e7c731862 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_9e7c731862(state, local_t2p_l4330_20a0f63e1a_0, local_t2p_l4331_935fde7894_1, local_t2p_l4332_0829010def_2, local_t2p_l4333_0d107f8b4b_3, local_t2p_l4334_786f59896d_4, local_t2p_l4335_19ab2afd94_5, local_t2p_l4336_ea826434d8_6, local_t2p_l4337_9eb41f09ce_7, local_t2p_l4338_d51f62dc48_8, local_t2p_l4339_a76bcf148f_9, local_t2p_l4340_f1f0a701ad_10, local_t2p_l4341_10865d4261_11, local_t2p_l4342_5c002719ae_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_9e7c731862"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_9e7c731862, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_9e7c731862:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_9e7c731862 = True
    with state._heap.frame(state, (local_t2p_l4330_20a0f63e1a_0, local_t2p_l4331_935fde7894_1, local_t2p_l4332_0829010def_2, local_t2p_l4333_0d107f8b4b_3, local_t2p_l4334_786f59896d_4, local_t2p_l4335_19ab2afd94_5, local_t2p_l4336_ea826434d8_6, local_t2p_l4337_9eb41f09ce_7, local_t2p_l4338_d51f62dc48_8, local_t2p_l4339_a76bcf148f_9, local_t2p_l4340_f1f0a701ad_10, local_t2p_l4341_10865d4261_11, local_t2p_l4342_5c002719ae_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4342_5c002719ae_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4342_5c002719ae_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4330_20a0f63e1a_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4331_935fde7894_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4332_0829010def_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4333_0d107f8b4b_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4334_786f59896d_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4335_19ab2afd94_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4336_ea826434d8_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4337_9eb41f09ce_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4338_d51f62dc48_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4339_a76bcf148f_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4340_f1f0a701ad_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4341_10865d4261_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18357_19_3ae4549e03(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture4.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture5.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture6.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture7.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture8.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture9.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture10.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture11.get()
                        value_68 = _Cell(value_67)
                        return value_44(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18357_19_3ae4549e03, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18357_19_3ae4549e03), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_69 = _roots.keep(value_44(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_15, value_19, value_70)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_95494931e2 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_95494931e2(state, local_t2p_l4400_f45c5dbc9a_0, local_t2p_l4401_57c725273b_1, local_t2p_l4402_077efa9bba_2, local_t2p_l4403_74a76124b8_3, local_t2p_l4404_ab29c744fa_4, local_t2p_l4405_75c0f6c74e_5, local_t2p_l4406_26619f6434_6, local_t2p_l4407_579d757210_7, local_t2p_l4408_d220908eca_8, local_t2p_l4409_57a0b27358_9, local_t2p_l4410_1923f92988_10, local_t2p_l4411_2d2ba2cc9b_11, local_t2p_l4412_7e36dbdda2_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_95494931e2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_95494931e2, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_95494931e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_95494931e2 = True
    with state._heap.frame(state, (local_t2p_l4400_f45c5dbc9a_0, local_t2p_l4401_57c725273b_1, local_t2p_l4402_077efa9bba_2, local_t2p_l4403_74a76124b8_3, local_t2p_l4404_ab29c744fa_4, local_t2p_l4405_75c0f6c74e_5, local_t2p_l4406_26619f6434_6, local_t2p_l4407_579d757210_7, local_t2p_l4408_d220908eca_8, local_t2p_l4409_57a0b27358_9, local_t2p_l4410_1923f92988_10, local_t2p_l4411_2d2ba2cc9b_11, local_t2p_l4412_7e36dbdda2_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4412_7e36dbdda2_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4412_7e36dbdda2_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("entry_19655")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("fiber")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = 0.0
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_26)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_23, value_28)
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_32)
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
                value_34 = local_t2p_l4412_7e36dbdda2_12.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4400_f45c5dbc9a_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4401_57c725273b_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4402_077efa9bba_2.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4403_74a76124b8_3.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4404_ab29c744fa_4.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4405_75c0f6c74e_5.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l4406_26619f6434_6.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l4407_579d757210_7.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l4408_d220908eca_8.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l4409_57a0b27358_9.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l4410_1923f92988_10.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l4411_2d2ba2cc9b_11.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18357_19_dd0969a1f4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture1.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture2.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture3.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture4.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture5.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture6.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture7.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture8.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture9.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture10.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture11.get()
                        value_84 = _Cell(value_83)
                        return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18357_19_dd0969a1f4, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18357_19_dd0969a1f4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_85 = _roots.keep(value_60(value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_86)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dfe5256679 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_dfe5256679(state, local_t2p_l5084_03a290f606_0, local_t2p_l5085_b35b114388_1, local_t2p_l5086_94a7490b89_2, local_t2p_l5087_f02fa06080_3, local_t2p_l5088_652994e2e3_4, local_t2p_l5089_e805c2227d_5, local_t2p_l5090_4b9058437e_6, local_t2p_l5091_0baa3d47ab_7, local_t2p_l5092_2f067398e0_8, local_t2p_l5093_99d1ecb983_9, local_t2p_l5094_bfed0206d6_10, local_t2p_l5095_9a905ebc83_11, local_t2p_l5096_dcb36aefd5_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_dfe5256679"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dfe5256679, unit_8312887ac02f, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dfe5256679:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dfe5256679 = True
    with state._heap.frame(state, (local_t2p_l5084_03a290f606_0, local_t2p_l5085_b35b114388_1, local_t2p_l5086_94a7490b89_2, local_t2p_l5087_f02fa06080_3, local_t2p_l5088_652994e2e3_4, local_t2p_l5089_e805c2227d_5, local_t2p_l5090_4b9058437e_6, local_t2p_l5091_0baa3d47ab_7, local_t2p_l5092_2f067398e0_8, local_t2p_l5093_99d1ecb983_9, local_t2p_l5094_bfed0206d6_10, local_t2p_l5095_9a905ebc83_11, local_t2p_l5096_dcb36aefd5_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5096_dcb36aefd5_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l5096_dcb36aefd5_12.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("entry_19024")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("fiber")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l5097_1c3b9fc206_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l5097_1c3b9fc206_22)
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
                        value_24 = local_t2p_l5097_1c3b9fc206_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "update"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l5098_0bf17748fd_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l5098_0bf17748fd_29)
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
                        value_31 = local_t2p_l5097_1c3b9fc206_22
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l5098_0bf17748fd_29
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l5099_e5e79b65eb_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l5099_e5e79b65eb_35)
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
                    value_37 = local_t2p_l5099_e5e79b65eb_35
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l5097_1c3b9fc206_22
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l5098_0bf17748fd_29
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l5096_dcb36aefd5_12.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell("entry_19024")
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_44, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("options")
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("config")
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = True
                            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _roots.keep(_Vector([value_53, value_56], 2))
                            local_t2p_l5100_e87849f283_57 = _roots.bind(_Cell(value_57))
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
                        value_59 = _roots.keep(local_t2p_l5100_e87849f283_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_38, value_40, value_42, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_64)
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
                value_66 = local_t2p_l5096_dcb36aefd5_12.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l5084_03a290f606_0.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l5085_b35b114388_1.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l5086_94a7490b89_2.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l5087_f02fa06080_3.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l5088_652994e2e3_4.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l5089_e805c2227d_5.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l5090_4b9058437e_6.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l5091_0baa3d47ab_7.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l5092_2f067398e0_8.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l5093_99d1ecb983_9.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l5094_bfed0206d6_10.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l5095_9a905ebc83_11.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_19_548ec26993(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_93 = capture0.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture1.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture2.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture3.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture4.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture5.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture6.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture7.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture8.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture9.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture10.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture11.get()
                        value_116 = _Cell(value_115)
                        return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_19_548ec26993, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_19_548ec26993), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_117 = _roots.keep(value_92(value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_67, value_118)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_d8504184f2 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_d8504184f2(state, local_t2p_l5291_9ddb10037d_0, local_t2p_l5292_63839b73bf_1, local_t2p_l5293_9b35db2f80_2, local_t2p_l5294_520b229a77_3, local_t2p_l5295_b2e15eb817_4, local_t2p_l5296_bfe8a426f6_5, local_t2p_l5297_f060f3899a_6, local_t2p_l5298_e8eb039dd5_7, local_t2p_l5299_762a8b4f77_8, local_t2p_l5300_8ec981af7a_9, local_t2p_l5301_8fc7f2667d_10, local_t2p_l5302_be6dd339f2_11, local_t2p_l5303_0b2bc9f838_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_d8504184f2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_d8504184f2, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_d8504184f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_d8504184f2 = True
    with state._heap.frame(state, (local_t2p_l5291_9ddb10037d_0, local_t2p_l5292_63839b73bf_1, local_t2p_l5293_9b35db2f80_2, local_t2p_l5294_520b229a77_3, local_t2p_l5295_b2e15eb817_4, local_t2p_l5296_bfe8a426f6_5, local_t2p_l5297_f060f3899a_6, local_t2p_l5298_e8eb039dd5_7, local_t2p_l5299_762a8b4f77_8, local_t2p_l5300_8ec981af7a_9, local_t2p_l5301_8fc7f2667d_10, local_t2p_l5302_be6dd339f2_11, local_t2p_l5303_0b2bc9f838_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5303_0b2bc9f838_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l5303_0b2bc9f838_12.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l5304_1b6217a742_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l5304_1b6217a742_18)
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
                        value_20 = local_t2p_l5304_1b6217a742_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "current"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l5305_3d3ae049eb_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l5305_3d3ae049eb_25)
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
                        value_27 = local_t2p_l5304_1b6217a742_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l5305_3d3ae049eb_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l5306_e90b16789a_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l5306_e90b16789a_31)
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
                    value_33 = local_t2p_l5306_e90b16789a_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l5304_1b6217a742_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l5305_3d3ae049eb_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l5303_0b2bc9f838_12.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("generation_18367")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_43], 1))
                            local_t2p_l5307_e540705e7c_44 = _roots.bind(_Cell(value_44))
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
                        value_46 = _roots.keep(local_t2p_l5307_e540705e7c_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                value_53 = not (value_52)
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_56)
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
                value_58 = local_t2p_l5303_0b2bc9f838_12.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l5291_9ddb10037d_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l5292_63839b73bf_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l5293_9b35db2f80_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l5294_520b229a77_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l5295_b2e15eb817_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l5296_bfe8a426f6_5.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l5297_f060f3899a_6.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l5298_e8eb039dd5_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l5299_762a8b4f77_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l5300_8ec981af7a_9.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l5301_8fc7f2667d_10.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l5302_be6dd339f2_11.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                def value_84(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18357_18_6749f34d22(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_85 = capture0.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture1.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture2.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture3.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture4.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture5.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture6.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture7.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture8.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture9.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture10.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture11.get()
                        value_108 = _Cell(value_107)
                        return value_84(value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18357_18_6749f34d22, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18357_18_6749f34d22), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_109 = _roots.keep(value_84(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83))
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_110)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f728bfab3d = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_f728bfab3d(state, local_t2p_l5321_a7607995af_0, local_t2p_l5322_1c91cb2c26_1, local_t2p_l5323_12f56841e2_2, local_t2p_l5324_1cfa864119_3, local_t2p_l5325_0ec1f60598_4, local_t2p_l5326_1934c956be_5, local_t2p_l5327_4d1ae57109_6, local_t2p_l5328_e586eb5758_7, local_t2p_l5329_47af0fc7df_8, local_t2p_l5330_0ea2cd5bfd_9, local_t2p_l5331_015244dc99_10, local_t2p_l5332_9e82840412_11, local_t2p_l5333_768fa0fcb4_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_f728bfab3d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f728bfab3d, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f728bfab3d:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f728bfab3d = True
    with state._heap.frame(state, (local_t2p_l5321_a7607995af_0, local_t2p_l5322_1c91cb2c26_1, local_t2p_l5323_12f56841e2_2, local_t2p_l5324_1cfa864119_3, local_t2p_l5325_0ec1f60598_4, local_t2p_l5326_1934c956be_5, local_t2p_l5327_4d1ae57109_6, local_t2p_l5328_e586eb5758_7, local_t2p_l5329_47af0fc7df_8, local_t2p_l5330_0ea2cd5bfd_9, local_t2p_l5331_015244dc99_10, local_t2p_l5332_9e82840412_11, local_t2p_l5333_768fa0fcb4_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5333_768fa0fcb4_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("row_18954")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5333_768fa0fcb4_12.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_15, value_16, value_20)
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
                value_22 = local_t2p_l5333_768fa0fcb4_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5321_a7607995af_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5322_1c91cb2c26_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5323_12f56841e2_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5324_1cfa864119_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5325_0ec1f60598_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5326_1934c956be_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5327_4d1ae57109_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5328_e586eb5758_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5329_47af0fc7df_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5330_0ea2cd5bfd_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5331_015244dc99_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5332_9e82840412_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_3ea296d32d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_3ea296d32d, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_3ea296d32d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_20323____1c4e53dadf = False
def fn_boot_1_script_src_mjs_t2p_call_20323____1c4e53dadf(state, local_t2p_l6149_ff32776877_0, local_t2p_l6150_0d596886d7_1, local_t2p_l6151_4806f7bfc0_2, local_t2p_l6152_3316fbe0cf_3, local_t2p_l6153_b6a48bd946_4, local_t2p_l6154_5f0abb6298_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_20323____1c4e53dadf"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_20323____1c4e53dadf, unit_757fa30fdc3a
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_20323____1c4e53dadf:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        _linked_fn_boot_1_script_src_mjs_t2p_call_20323____1c4e53dadf = True
    with state._heap.frame(state, (local_t2p_l6149_ff32776877_0, local_t2p_l6150_0d596886d7_1, local_t2p_l6151_4806f7bfc0_2, local_t2p_l6152_3316fbe0cf_3, local_t2p_l6153_b6a48bd946_4, local_t2p_l6154_5f0abb6298_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6149_ff32776877_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6150_0d596886d7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6154_5f0abb6298_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6151_4806f7bfc0_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6152_3316fbe0cf_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_fn_20323____7ea6ea01a4(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn_boot_1_script_src_mjs_t2p_method_24957___6ca969b905 = False
def fn_boot_1_script_src_mjs_t2p_method_24957___6ca969b905(state, local_t2p_l6348_9047630dcd_0, local_t2p_l6349_bafd3b11ac_1, local_t2p_l6350_081eef937c_2, local_t2p_l6351_9c4d87e5f5_3, local_t2p_l6352_f1cb6c3c98_4, local_t2p_l6353_2c7a30c4df_5, local_t2p_l6354_5303005c85_6, local_t2p_l6355_2ddcd50305_7, local_t2p_l6356_7dbf6131b7_8, local_t2p_l6357_9fed5f5097_9, local_t2p_l6358_aa16159158_10, local_t2p_l6359_4199fbbcae_11, local_t2p_l6360_4da2700e68_12, local_t2p_l6361_b4ef647868_13, local_t2p_l6362_b382f491e1_14, local_t2p_l6363_e0bed81098_15, local_t2p_l6364_ae9e73af29_16, local_t2p_l6365_7e316e187d_17, local_t2p_l6366_a6c327e867_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_24957___6ca969b905"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_24957___6ca969b905, unit_4d89f1d7a209, unit_969820d42421, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_24957___6ca969b905:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_method_24957___6ca969b905 = True
    with state._heap.frame(state, (local_t2p_l6348_9047630dcd_0, local_t2p_l6349_bafd3b11ac_1, local_t2p_l6350_081eef937c_2, local_t2p_l6351_9c4d87e5f5_3, local_t2p_l6352_f1cb6c3c98_4, local_t2p_l6353_2c7a30c4df_5, local_t2p_l6354_5303005c85_6, local_t2p_l6355_2ddcd50305_7, local_t2p_l6356_7dbf6131b7_8, local_t2p_l6357_9fed5f5097_9, local_t2p_l6358_aa16159158_10, local_t2p_l6359_4199fbbcae_11, local_t2p_l6360_4da2700e68_12, local_t2p_l6361_b4ef647868_13, local_t2p_l6362_b382f491e1_14, local_t2p_l6363_e0bed81098_15, local_t2p_l6364_ae9e73af29_16, local_t2p_l6365_7e316e187d_17, local_t2p_l6366_a6c327e867_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l6365_7e316e187d_17.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("moduleListeners")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l6367_4376256e81_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l6367_4376256e81_23)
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
                        value_25 = local_t2p_l6367_4376256e81_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "add"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l6368_6d9e5dec76_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l6368_6d9e5dec76_30)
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
                        value_32 = local_t2p_l6367_4376256e81_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l6368_6d9e5dec76_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l6369_290b5fdf21_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l6369_290b5fdf21_36)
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
                    value_38 = local_t2p_l6369_290b5fdf21_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l6367_4376256e81_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l6368_6d9e5dec76_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        try:
                            value_44 = local_t2p_l6366_a6c327e867_18.get()
                            value_45 = _Cell(value_44)
                            value_46 = _Vector([value_45], 1)
                            local_t2p_l6370_33a1bad84a_46 = _roots.bind(_Cell(value_46))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l6370_33a1bad84a_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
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
                value_53 = _Cell("")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(0.0)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("()=>{this.moduleListeners.delete(listener)}")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l6348_9047630dcd_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l6365_7e316e187d_17.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l6366_a6c327e867_18.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                def value_64(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_25025____1db262946e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_65 = capture0.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture1.get()
                        value_68 = _storage._copy_e18b50ad06c684(value_67, True)
                        value_69 = _Cell(value_68)
                        value_70 = capture2.get()
                        value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                        value_72 = _Cell(value_71)
                        return value_64(value_66, value_69, value_72)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_25025____1db262946e, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_call_25025____1db262946e), (state, capture0, capture1, capture2,))
                value_73 = _roots.keep(value_64(value_59, value_61, value_63))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_53, value_54, value_55, value_56, value_57, value_74)
                _stmt_stack[-1].append(value_75)
                _roots.operands[0].append(value_75)
                return value_75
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
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_76)
                return value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_cd6a0d451b = False
def fn_boot_1_script_src_mjs_t2p_genmethod_2507_cd6a0d451b(state, local_t2p_l6390_cd84d5608f_0, local_t2p_l6391_f244f55d69_1, local_t2p_l6392_72c5361a04_2, local_t2p_l6393_1965959120_3, local_t2p_l6394_fd92d99cf7_4, local_t2p_l6395_c0f7ede430_5, local_t2p_l6396_55efd35139_6, local_t2p_l6397_34ee737548_7, local_t2p_l6398_639febf0e8_8, local_t2p_l6399_630e9ec092_9, local_t2p_l6400_3aea37731f_10, local_t2p_l6401_547c7200b0_11, local_t2p_l6402_c2fd9e9bf7_12, local_t2p_l6403_e4c9eb5b35_13, local_t2p_l6404_a9ebb170b3_14, local_t2p_l6405_03316d618e_15, local_t2p_l6406_97d3c15d78_16, local_t2p_l6407_eb865fe1e5_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_genmethod_2507_cd6a0d451b"
    global _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_cd6a0d451b, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_cd6a0d451b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_cd6a0d451b = True
    with state._heap.frame(state, (local_t2p_l6390_cd84d5608f_0, local_t2p_l6391_f244f55d69_1, local_t2p_l6392_72c5361a04_2, local_t2p_l6393_1965959120_3, local_t2p_l6394_fd92d99cf7_4, local_t2p_l6395_c0f7ede430_5, local_t2p_l6396_55efd35139_6, local_t2p_l6397_34ee737548_7, local_t2p_l6398_639febf0e8_8, local_t2p_l6399_630e9ec092_9, local_t2p_l6400_3aea37731f_10, local_t2p_l6401_547c7200b0_11, local_t2p_l6402_c2fd9e9bf7_12, local_t2p_l6403_e4c9eb5b35_13, local_t2p_l6404_a9ebb170b3_14, local_t2p_l6405_03316d618e_15, local_t2p_l6406_97d3c15d78_16, local_t2p_l6407_eb865fe1e5_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6407_eb865fe1e5_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_22)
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

_linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_728e7fc7ca = False
def fn_boot_1_script_src_mjs_t2p_genmethod_2507_728e7fc7ca(state, local_t2p_l6408_f06e313bcf_0, local_t2p_l6409_2449cbb814_1, local_t2p_l6410_539d149342_2, local_t2p_l6411_cef7b3cde4_3, local_t2p_l6412_84099ccb17_4, local_t2p_l6413_823b2a097c_5, local_t2p_l6414_64284d0821_6, local_t2p_l6415_705a115dac_7, local_t2p_l6416_aebafea8c6_8, local_t2p_l6417_346c26da05_9, local_t2p_l6418_178bdb92fd_10, local_t2p_l6419_ecebcb4fef_11, local_t2p_l6420_b9dbb1beb9_12, local_t2p_l6421_fcf9035270_13, local_t2p_l6422_591f54e745_14, local_t2p_l6423_8e6c104431_15, local_t2p_l6424_fe1d9a9dbc_16, local_t2p_l6425_61ff743527_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_genmethod_2507_728e7fc7ca"
    global _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_728e7fc7ca, unit_9c1b629d12e9, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_728e7fc7ca:
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_728e7fc7ca = True
    with state._heap.frame(state, (local_t2p_l6408_f06e313bcf_0, local_t2p_l6409_2449cbb814_1, local_t2p_l6410_539d149342_2, local_t2p_l6411_cef7b3cde4_3, local_t2p_l6412_84099ccb17_4, local_t2p_l6413_823b2a097c_5, local_t2p_l6414_64284d0821_6, local_t2p_l6415_705a115dac_7, local_t2p_l6416_aebafea8c6_8, local_t2p_l6417_346c26da05_9, local_t2p_l6418_178bdb92fd_10, local_t2p_l6419_ecebcb4fef_11, local_t2p_l6420_b9dbb1beb9_12, local_t2p_l6421_fcf9035270_13, local_t2p_l6422_591f54e745_14, local_t2p_l6423_8e6c104431_15, local_t2p_l6424_fe1d9a9dbc_16, local_t2p_l6425_61ff743527_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6425_61ff743527_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6425_61ff743527_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l6408_f06e313bcf_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6409_2449cbb814_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6410_539d149342_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6411_cef7b3cde4_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6412_84099ccb17_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6413_823b2a097c_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6414_64284d0821_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6415_705a115dac_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6416_aebafea8c6_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6417_346c26da05_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6418_178bdb92fd_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6419_ecebcb4fef_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6420_b9dbb1beb9_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6421_fcf9035270_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6422_591f54e745_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6423_8e6c104431_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6424_fe1d9a9dbc_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_genmethod_2507_cd6a0d451b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(fn_boot_1_script_src_mjs_t2p_genmethod_2507_cd6a0d451b, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_genmethod_2507_cd6a0d451b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771(state, value_20, value_24, value_95)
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

_linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_3bcf1804ac = False
def fn_boot_1_script_src_mjs_t2p_genmethod_2507_3bcf1804ac(state, local_t2p_l6614_844309ae70_0, local_t2p_l6615_af58ee4183_1, local_t2p_l6616_ae02293f16_2, local_t2p_l6617_2786f620d2_3, local_t2p_l6618_e384ac8a59_4, local_t2p_l6619_c62f9c7f66_5, local_t2p_l6620_736cabd12a_6, local_t2p_l6621_713a6533ee_7, local_t2p_l6622_809d7bba7e_8, local_t2p_l6623_e317ad53d2_9, local_t2p_l6624_2bba745a48_10, local_t2p_l6625_666ae533e4_11, local_t2p_l6626_321d13c9ec_12, local_t2p_l6627_e6ec1351c5_13, local_t2p_l6628_0c0c57ada7_14, local_t2p_l6629_aa00f124e4_15, local_t2p_l6630_327dc096d0_16, local_t2p_l6631_25d184094d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_genmethod_2507_3bcf1804ac"
    global _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_3bcf1804ac, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_3bcf1804ac:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_3bcf1804ac = True
    with state._heap.frame(state, (local_t2p_l6614_844309ae70_0, local_t2p_l6615_af58ee4183_1, local_t2p_l6616_ae02293f16_2, local_t2p_l6617_2786f620d2_3, local_t2p_l6618_e384ac8a59_4, local_t2p_l6619_c62f9c7f66_5, local_t2p_l6620_736cabd12a_6, local_t2p_l6621_713a6533ee_7, local_t2p_l6622_809d7bba7e_8, local_t2p_l6623_e317ad53d2_9, local_t2p_l6624_2bba745a48_10, local_t2p_l6625_666ae533e4_11, local_t2p_l6626_321d13c9ec_12, local_t2p_l6627_e6ec1351c5_13, local_t2p_l6628_0c0c57ada7_14, local_t2p_l6629_aa00f124e4_15, local_t2p_l6630_327dc096d0_16, local_t2p_l6631_25d184094d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6631_25d184094d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6614_844309ae70_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l6615_af58ee4183_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6616_ae02293f16_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6617_2786f620d2_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6618_e384ac8a59_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6619_c62f9c7f66_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6620_736cabd12a_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6621_713a6533ee_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6622_809d7bba7e_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6623_e317ad53d2_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6624_2bba745a48_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6625_666ae533e4_11.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6626_321d13c9ec_12.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6627_e6ec1351c5_13.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6628_0c0c57ada7_14.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6629_aa00f124e4_15.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6630_327dc096d0_16.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_genmethod_2507_aa82b109eb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture1.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture2.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture3.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture4.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture5.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture6.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture7.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture8.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture9.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture10.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture11.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture12.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture13.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture14.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture15.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture16.get()
                        value_91 = _Cell(value_90)
                        return value_57(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_genmethod_2507_aa82b109eb, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_genmethod_2507_aa82b109eb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_92 = _roots.keep(value_57(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56))
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_20, value_22, value_93)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_25174____0a671e98b1 = False
def fn_boot_1_script_src_mjs_t2p_call_25174____0a671e98b1(state, local_t2p_l6672_c899f9cbdb_0, local_t2p_l6673_992172eb0d_1, local_t2p_l6674_928052455f_2, local_t2p_l6675_8c14fe4d6a_3, local_t2p_l6676_cfdf0cb69b_4, local_t2p_l6677_9cc688e88f_5, local_t2p_l6678_08548a8ba5_6, local_t2p_l6679_2aad9bf2a2_7, local_t2p_l6680_2439fa06cc_8, local_t2p_l6681_06bae5d152_9, local_t2p_l6682_aafc46307c_10, local_t2p_l6683_b152b96698_11, local_t2p_l6684_18d16735b1_12, local_t2p_l6685_7a15bd9b62_13, local_t2p_l6686_fc7ea91523_14, local_t2p_l6687_0688b68b63_15, local_t2p_l6688_d77cc566c6_16, local_t2p_l6689_59ec7e5a22_17, local_t2p_l6690_5d76ec3ee3_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_25174____0a671e98b1"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_25174____0a671e98b1, unit_06e791b0c2d8
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_25174____0a671e98b1:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        _linked_fn_boot_1_script_src_mjs_t2p_call_25174____0a671e98b1 = True
    with state._heap.frame(state, (local_t2p_l6672_c899f9cbdb_0, local_t2p_l6673_992172eb0d_1, local_t2p_l6674_928052455f_2, local_t2p_l6675_8c14fe4d6a_3, local_t2p_l6676_cfdf0cb69b_4, local_t2p_l6677_9cc688e88f_5, local_t2p_l6678_08548a8ba5_6, local_t2p_l6679_2aad9bf2a2_7, local_t2p_l6680_2439fa06cc_8, local_t2p_l6681_06bae5d152_9, local_t2p_l6682_aafc46307c_10, local_t2p_l6683_b152b96698_11, local_t2p_l6684_18d16735b1_12, local_t2p_l6685_7a15bd9b62_13, local_t2p_l6686_fc7ea91523_14, local_t2p_l6687_0688b68b63_15, local_t2p_l6688_d77cc566c6_16, local_t2p_l6689_59ec7e5a22_17, local_t2p_l6690_5d76ec3ee3_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l6672_c899f9cbdb_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l6673_992172eb0d_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l6674_928052455f_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l6675_8c14fe4d6a_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l6676_cfdf0cb69b_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l6677_9cc688e88f_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l6678_08548a8ba5_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l6679_2aad9bf2a2_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l6680_2439fa06cc_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l6681_06bae5d152_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l6682_aafc46307c_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l6683_b152b96698_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l6684_18d16735b1_12.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l6685_7a15bd9b62_13.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l6686_fc7ea91523_14.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l6687_0688b68b63_15.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l6688_d77cc566c6_16.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l6689_59ec7e5a22_17.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_method_25174___649f947028(state, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55)
                _stmt_stack[-1].append(value_56)
                _roots.operands[0].append(value_56)
                return value_56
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_fdb626b6c7 = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_fdb626b6c7(state, local_t2p_l6691_b15ed15c37_0, local_t2p_l6692_6d98d546c8_1, local_t2p_l6693_1568e2e876_2, local_t2p_l6694_e27c559b41_3, local_t2p_l6695_8aa007aaf4_4, local_t2p_l6696_d76fa28eb7_5, local_t2p_l6697_ad0359b3fb_6, local_t2p_l6698_9dca06a8aa_7, local_t2p_l6699_2ade193668_8, local_t2p_l6700_e1f23c1dec_9, local_t2p_l6701_b3ea44cd86_10, local_t2p_l6702_e989d83d40_11, local_t2p_l6703_7b0bdbe730_12, local_t2p_l6704_46f5013c8e_13, local_t2p_l6705_a9ea99bc5f_14, local_t2p_l6706_dc4cecd325_15, local_t2p_l6707_4efd147c80_16, local_t2p_l6708_e4c04f3b7d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_fdb626b6c7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_fdb626b6c7, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_fdb626b6c7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_fdb626b6c7 = True
    with state._heap.frame(state, (local_t2p_l6691_b15ed15c37_0, local_t2p_l6692_6d98d546c8_1, local_t2p_l6693_1568e2e876_2, local_t2p_l6694_e27c559b41_3, local_t2p_l6695_8aa007aaf4_4, local_t2p_l6696_d76fa28eb7_5, local_t2p_l6697_ad0359b3fb_6, local_t2p_l6698_9dca06a8aa_7, local_t2p_l6699_2ade193668_8, local_t2p_l6700_e1f23c1dec_9, local_t2p_l6701_b3ea44cd86_10, local_t2p_l6702_e989d83d40_11, local_t2p_l6703_7b0bdbe730_12, local_t2p_l6704_46f5013c8e_13, local_t2p_l6705_a9ea99bc5f_14, local_t2p_l6706_dc4cecd325_15, local_t2p_l6707_4efd147c80_16, local_t2p_l6708_e4c04f3b7d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6708_e4c04f3b7d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_22)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_35ba9a40ad = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_35ba9a40ad(state, local_t2p_l6890_5a083e9aba_0, local_t2p_l6891_45b0384eab_1, local_t2p_l6892_c1c3b51dd3_2, local_t2p_l6893_048f582952_3, local_t2p_l6894_4f0f8886ca_4, local_t2p_l6895_91b54014d8_5, local_t2p_l6896_c3e074250c_6, local_t2p_l6897_964c012035_7, local_t2p_l6898_002b5ede22_8, local_t2p_l6899_08711dff7e_9, local_t2p_l6900_9194a25e76_10, local_t2p_l6901_278405ffde_11, local_t2p_l6902_fc1e4aef99_12, local_t2p_l6903_a0eb429ec4_13, local_t2p_l6904_9253c1ead3_14, local_t2p_l6905_330868561d_15, local_t2p_l6906_e9f491a4d0_16, local_t2p_l6907_4279a7ff70_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_35ba9a40ad"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_35ba9a40ad, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_35ba9a40ad:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_35ba9a40ad = True
    with state._heap.frame(state, (local_t2p_l6890_5a083e9aba_0, local_t2p_l6891_45b0384eab_1, local_t2p_l6892_c1c3b51dd3_2, local_t2p_l6893_048f582952_3, local_t2p_l6894_4f0f8886ca_4, local_t2p_l6895_91b54014d8_5, local_t2p_l6896_c3e074250c_6, local_t2p_l6897_964c012035_7, local_t2p_l6898_002b5ede22_8, local_t2p_l6899_08711dff7e_9, local_t2p_l6900_9194a25e76_10, local_t2p_l6901_278405ffde_11, local_t2p_l6902_fc1e4aef99_12, local_t2p_l6903_a0eb429ec4_13, local_t2p_l6904_9253c1ead3_14, local_t2p_l6905_330868561d_15, local_t2p_l6906_e9f491a4d0_16, local_t2p_l6907_4279a7ff70_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6907_4279a7ff70_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packages_25268")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l6907_4279a7ff70_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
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
                value_27 = local_t2p_l6907_4279a7ff70_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6890_5a083e9aba_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6891_45b0384eab_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6892_c1c3b51dd3_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6893_048f582952_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6894_4f0f8886ca_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6895_91b54014d8_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6896_c3e074250c_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6897_964c012035_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6898_002b5ede22_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6899_08711dff7e_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6900_9194a25e76_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6901_278405ffde_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6902_fc1e4aef99_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6903_a0eb429ec4_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6904_9253c1ead3_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l6905_330868561d_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l6906_e9f491a4d0_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_25247_25_9152927181(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_25247_25_9152927181, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_25247_25_9152927181), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_2df2dd74fb = False
def fn_boot_1_script_src_mjs_t2p_async_28846_30_2df2dd74fb(state, local_t2p_l8013_9faf789b04_0, local_t2p_l8014_2856fb982c_1, local_t2p_l8015_1e783661df_2, local_t2p_l8016_b14c542232_3, local_t2p_l8017_9a5c702c09_4, local_t2p_l8018_cf4d45ceba_5, local_t2p_l8019_f25b60c865_6, local_t2p_l8020_f537b73b8c_7, local_t2p_l8021_190f22b7ec_8, local_t2p_l8022_b361a5dfb3_9, local_t2p_l8023_7a5a665339_10, local_t2p_l8024_85b9e5c6cf_11, local_t2p_l8025_d5185f4699_12, local_t2p_l8026_16c53be827_13, local_t2p_l8027_effbc7f02f_14, local_t2p_l8028_c01bcf3527_15, local_t2p_l8029_102766c9fe_16, local_t2p_l8030_8496a59b03_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_30_2df2dd74fb"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_2df2dd74fb, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_2df2dd74fb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_2df2dd74fb = True
    with state._heap.frame(state, (local_t2p_l8013_9faf789b04_0, local_t2p_l8014_2856fb982c_1, local_t2p_l8015_1e783661df_2, local_t2p_l8016_b14c542232_3, local_t2p_l8017_9a5c702c09_4, local_t2p_l8018_cf4d45ceba_5, local_t2p_l8019_f25b60c865_6, local_t2p_l8020_f537b73b8c_7, local_t2p_l8021_190f22b7ec_8, local_t2p_l8022_b361a5dfb3_9, local_t2p_l8023_7a5a665339_10, local_t2p_l8024_85b9e5c6cf_11, local_t2p_l8025_d5185f4699_12, local_t2p_l8026_16c53be827_13, local_t2p_l8027_effbc7f02f_14, local_t2p_l8028_c01bcf3527_15, local_t2p_l8029_102766c9fe_16, local_t2p_l8030_8496a59b03_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8030_8496a59b03_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8030_8496a59b03_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_20, value_24)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_229d42e283 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_29_229d42e283(state, local_t2p_l8471_658c7ebe61_0, local_t2p_l8472_2c9f4f64ba_1, local_t2p_l8473_4c57588af4_2, local_t2p_l8474_6870e16d1b_3, local_t2p_l8475_b3c04cb184_4, local_t2p_l8476_657c73fe76_5, local_t2p_l8477_5a453b852b_6, local_t2p_l8478_ea71bd7024_7, local_t2p_l8479_6e6445ce55_8, local_t2p_l8480_233b54863c_9, local_t2p_l8481_887e8b869a_10, local_t2p_l8482_11a6c53a9d_11, local_t2p_l8483_46c639416f_12, local_t2p_l8484_8f9e1104d1_13, local_t2p_l8485_293ddac7e4_14, local_t2p_l8486_032807d4e6_15, local_t2p_l8487_7edc8f583b_16, local_t2p_l8488_8a4a4ba4fe_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_29_229d42e283"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_229d42e283, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_229d42e283:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_229d42e283 = True
    with state._heap.frame(state, (local_t2p_l8471_658c7ebe61_0, local_t2p_l8472_2c9f4f64ba_1, local_t2p_l8473_4c57588af4_2, local_t2p_l8474_6870e16d1b_3, local_t2p_l8475_b3c04cb184_4, local_t2p_l8476_657c73fe76_5, local_t2p_l8477_5a453b852b_6, local_t2p_l8478_ea71bd7024_7, local_t2p_l8479_6e6445ce55_8, local_t2p_l8480_233b54863c_9, local_t2p_l8481_887e8b869a_10, local_t2p_l8482_11a6c53a9d_11, local_t2p_l8483_46c639416f_12, local_t2p_l8484_8f9e1104d1_13, local_t2p_l8485_293ddac7e4_14, local_t2p_l8486_032807d4e6_15, local_t2p_l8487_7edc8f583b_16, local_t2p_l8488_8a4a4ba4fe_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8488_8a4a4ba4fe_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8488_8a4a4ba4fe_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("attempt_29260")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l8488_8a4a4ba4fe_17.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("preferred_29131")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _roots.keep(_Vector([value_32], 1))
                        local_t2p_l8489_0d55963ede_33 = _roots.bind(_Cell(value_33))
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
                    value_35 = _roots.keep(local_t2p_l8489_0d55963ede_33)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("attempt")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_37, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_41)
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
                value_43 = local_t2p_l8488_8a4a4ba4fe_17.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8471_658c7ebe61_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8472_2c9f4f64ba_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8473_4c57588af4_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8474_6870e16d1b_3.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8475_b3c04cb184_4.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8476_657c73fe76_5.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8477_5a453b852b_6.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8478_ea71bd7024_7.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l8479_6e6445ce55_8.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l8480_233b54863c_9.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l8481_887e8b869a_10.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l8482_11a6c53a9d_11.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l8483_46c639416f_12.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l8484_8f9e1104d1_13.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l8485_293ddac7e4_14.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l8486_032807d4e6_15.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l8487_7edc8f583b_16.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                def value_79(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28846_29_b9e0fbea07(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_80 = capture0.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture1.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture2.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture3.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture4.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture5.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture6.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture7.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture8.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture9.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture10.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture11.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture12.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture13.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture14.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture15.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture16.get()
                        value_113 = _Cell(value_112)
                        return value_79(value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28846_29_b9e0fbea07, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28846_29_b9e0fbea07), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_114 = _roots.keep(value_79(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78))
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_115)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_16628dd4cb = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_16628dd4cb(state, local_t2p_l8664_2ce462ffec_0, local_t2p_l8665_992b089a45_1, local_t2p_l8666_c4ec30740f_2, local_t2p_l8667_75c8ca1e93_3, local_t2p_l8668_70080e6f52_4, local_t2p_l8669_e2fdba1e63_5, local_t2p_l8670_343f2f9550_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_16628dd4cb"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_16628dd4cb, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_dc70437d8a30, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_16628dd4cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_16628dd4cb = True
    with state._heap.frame(state, (local_t2p_l8664_2ce462ffec_0, local_t2p_l8665_992b089a45_1, local_t2p_l8666_c4ec30740f_2, local_t2p_l8667_75c8ca1e93_3, local_t2p_l8668_70080e6f52_4, local_t2p_l8669_e2fdba1e63_5, local_t2p_l8670_343f2f9550_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l8668_70080e6f52_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l8671_b1551d1228_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l8671_b1551d1228_10)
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
                        value_12 = local_t2p_l8671_b1551d1228_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "push"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l8672_caf5f53ce7_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l8672_caf5f53ce7_17)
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
                        value_19 = local_t2p_l8671_b1551d1228_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l8672_caf5f53ce7_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l8673_7d37d5ee25_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l8673_7d37d5ee25_23)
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
                    value_25 = local_t2p_l8673_7d37d5ee25_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l8671_b1551d1228_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l8672_caf5f53ce7_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = ""
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l8670_343f2f9550_6.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("url_29274")
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_35, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_33, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = ": loaded without registering \""
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l8667_75c8ca1e93_3.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = "\" via __ModuleLoader__.load"
                            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_51, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_45, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_42, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _roots.keep(_Vector([value_60], 1))
                            local_t2p_l8674_e7d431ee06_61 = _roots.bind(_Cell(value_61))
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
                        value_63 = _roots.keep(local_t2p_l8674_e7d431ee06_61)
                        value_64 = value_63
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = value_66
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
                value_68 = local_t2p_l8670_343f2f9550_6.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l8664_2ce462ffec_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l8665_992b089a45_1.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l8666_c4ec30740f_2.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l8667_75c8ca1e93_3.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l8668_70080e6f52_4.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l8669_e2fdba1e63_5.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                def value_82(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_29268_29_5fca00fff6(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_83 = capture0.get()
                        value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                        value_85 = _Cell(value_84)
                        value_86 = capture1.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture2.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture3.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture4.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture5.get()
                        value_95 = _Cell(value_94)
                        return value_82(value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_29268_29_5fca00fff6, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_29268_29_5fca00fff6), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_96 = _roots.keep(value_82(value_71, value_73, value_75, value_77, value_79, value_81))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_97)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_c717b97548 = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_c717b97548(state, local_t2p_l8696_af7e592c4f_0, local_t2p_l8697_3a3f90e50b_1, local_t2p_l8698_2b1e758301_2, local_t2p_l8699_26ba2071c2_3, local_t2p_l8700_7a757944d4_4, local_t2p_l8701_9d8055f880_5, local_t2p_l8702_9d0df49432_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_c717b97548"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_c717b97548, unit_757fa30fdc3a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_c717b97548:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_c717b97548 = True
    with state._heap.frame(state, (local_t2p_l8696_af7e592c4f_0, local_t2p_l8697_3a3f90e50b_1, local_t2p_l8698_2b1e758301_2, local_t2p_l8699_26ba2071c2_3, local_t2p_l8700_7a757944d4_4, local_t2p_l8701_9d8055f880_5, local_t2p_l8702_9d0df49432_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8702_9d0df49432_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l8702_9d0df49432_6.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("factories")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l8703_d3192f230a_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l8703_d3192f230a_15)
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
                        value_17 = local_t2p_l8703_d3192f230a_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "has"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l8704_9dae639a52_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l8704_9dae639a52_22)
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
                        value_24 = local_t2p_l8703_d3192f230a_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8704_9dae639a52_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l8705_dbb9c6301a_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l8705_dbb9c6301a_28)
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
                    value_30 = local_t2p_l8705_dbb9c6301a_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l8703_d3192f230a_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l8704_9dae639a52_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l8699_26ba2071c2_3.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_39], 1))
                            local_t2p_l8706_b0ec3e86d5_40 = _roots.bind(_Cell(value_40))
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
                        value_42 = _roots.keep(local_t2p_l8706_b0ec3e86d5_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_47)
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
                value_49 = local_t2p_l8702_9d0df49432_6.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8696_af7e592c4f_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8697_3a3f90e50b_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8698_2b1e758301_2.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8699_26ba2071c2_3.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8700_7a757944d4_4.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l8701_9d8055f880_5.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_29268_29_fcdfb812a8(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture1.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture2.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture3.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture4.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture5.get()
                        value_76 = _Cell(value_75)
                        return value_63(value_66, value_68, value_70, value_72, value_74, value_76)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_29268_29_fcdfb812a8, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_29268_29_fcdfb812a8), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_77 = _roots.keep(value_63(value_52, value_54, value_56, value_58, value_60, value_62))
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_78)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_b375da2f0a = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_b375da2f0a(state, local_t2p_l8714_527c0f9454_0, local_t2p_l8715_db4f7bef7c_1, local_t2p_l8716_4586440cd7_2, local_t2p_l8717_bc2f2c87c9_3, local_t2p_l8718_ecfa66af74_4, local_t2p_l8719_d69d713e25_5, local_t2p_l8720_26aba180d9_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_b375da2f0a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_b375da2f0a, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_b375da2f0a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_b375da2f0a = True
    with state._heap.frame(state, (local_t2p_l8714_527c0f9454_0, local_t2p_l8715_db4f7bef7c_1, local_t2p_l8716_4586440cd7_2, local_t2p_l8717_bc2f2c87c9_3, local_t2p_l8718_ecfa66af74_4, local_t2p_l8719_d69d713e25_5, local_t2p_l8720_26aba180d9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8720_26aba180d9_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8720_26aba180d9_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_9, value_13)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_9e4400d66b = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_9e4400d66b(state, local_t2p_l9733_71af90a1df_0, local_t2p_l9734_20abaf145d_1, local_t2p_l9735_17c59889e0_2, local_t2p_l9736_95a212f01a_3, local_t2p_l9737_4abce5e651_4, local_t2p_l9738_8be0b7b034_5, local_t2p_l9739_dace57e27e_6, local_t2p_l9740_a895ada979_7, local_t2p_l9741_db6846ac31_8, local_t2p_l9742_57c01e29e9_9, local_t2p_l9743_260b7d964f_10, local_t2p_l9744_f80982f2d5_11, local_t2p_l9745_7c50ace3a6_12, local_t2p_l9746_e7eaa7a05d_13, local_t2p_l9747_103827251b_14, local_t2p_l9748_fe5f4db511_15, local_t2p_l9749_a4987a6bda_16, local_t2p_l9750_00188bf2c8_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_9e4400d66b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_9e4400d66b, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_9e4400d66b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_9e4400d66b = True
    with state._heap.frame(state, (local_t2p_l9733_71af90a1df_0, local_t2p_l9734_20abaf145d_1, local_t2p_l9735_17c59889e0_2, local_t2p_l9736_95a212f01a_3, local_t2p_l9737_4abce5e651_4, local_t2p_l9738_8be0b7b034_5, local_t2p_l9739_dace57e27e_6, local_t2p_l9740_a895ada979_7, local_t2p_l9741_db6846ac31_8, local_t2p_l9742_57c01e29e9_9, local_t2p_l9743_260b7d964f_10, local_t2p_l9744_f80982f2d5_11, local_t2p_l9745_7c50ace3a6_12, local_t2p_l9746_e7eaa7a05d_13, local_t2p_l9747_103827251b_14, local_t2p_l9748_fe5f4db511_15, local_t2p_l9749_a4987a6bda_16, local_t2p_l9750_00188bf2c8_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9750_00188bf2c8_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9733_71af90a1df_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l9734_20abaf145d_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l9735_17c59889e0_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9736_95a212f01a_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9737_4abce5e651_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9738_8be0b7b034_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9739_dace57e27e_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9740_a895ada979_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9741_db6846ac31_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9742_57c01e29e9_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9743_260b7d964f_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9744_f80982f2d5_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9745_7c50ace3a6_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9746_e7eaa7a05d_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9747_103827251b_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9748_fe5f4db511_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9749_a4987a6bda_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_30394_30_8123098b4e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture2.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture3.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture4.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture5.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture6.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture7.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture8.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture9.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture10.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture11.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture12.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture13.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture14.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture15.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture16.get()
                        value_89 = _Cell(value_88)
                        return value_55(value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_30394_30_8123098b4e, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_30394_30_8123098b4e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_90 = _roots.keep(value_55(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54))
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(1.0)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_20, value_91, value_92)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_044b729e54 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_044b729e54(state, local_t2p_l9985_2ad50a3b7a_0, local_t2p_l9986_6f12282526_1, local_t2p_l9987_209f6dc9d6_2, local_t2p_l9988_6017defe51_3, local_t2p_l9989_e94dbf540a_4, local_t2p_l9990_bc93a18985_5, local_t2p_l9991_488c03e9bc_6, local_t2p_l9992_f3d16de50a_7, local_t2p_l9993_4e3a1dcb6f_8, local_t2p_l9994_cd6e6e572f_9, local_t2p_l9995_17e9e7bcae_10, local_t2p_l9996_1d63bb1be5_11, local_t2p_l9997_daba96127b_12, local_t2p_l9998_f4bca07cb5_13, local_t2p_l9999_fb13b37a78_14, local_t2p_l10000_3951375c97_15, local_t2p_l10001_5cbef794c0_16, local_t2p_l10002_2b67838b50_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_044b729e54"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_044b729e54, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_ac73ed8aef22, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_044b729e54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_044b729e54 = True
    with state._heap.frame(state, (local_t2p_l9985_2ad50a3b7a_0, local_t2p_l9986_6f12282526_1, local_t2p_l9987_209f6dc9d6_2, local_t2p_l9988_6017defe51_3, local_t2p_l9989_e94dbf540a_4, local_t2p_l9990_bc93a18985_5, local_t2p_l9991_488c03e9bc_6, local_t2p_l9992_f3d16de50a_7, local_t2p_l9993_4e3a1dcb6f_8, local_t2p_l9994_cd6e6e572f_9, local_t2p_l9995_17e9e7bcae_10, local_t2p_l9996_1d63bb1be5_11, local_t2p_l9997_daba96127b_12, local_t2p_l9998_f4bca07cb5_13, local_t2p_l9999_fb13b37a78_14, local_t2p_l10000_3951375c97_15, local_t2p_l10001_5cbef794c0_16, local_t2p_l10002_2b67838b50_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10002_2b67838b50_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l10003_0da41068ed_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = _roots.keep(local_t2p_l10003_0da41068ed_21)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l10002_2b67838b50_17.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("open_30413")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSpreadInto_288096____98a90c0f8f(state, value_24, value_29)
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
                        value_31 = local_t2p_l10003_0da41068ed_21.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l10002_2b67838b50_17.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("row_30409")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("id")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = value_31.capacity
                        try:
                            value_31.cells.append(_Cell(value_38))
                            value_40 = len(value_31.cells)
                            value_31.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                            if value_31.capacity != value_39:
                                value_31.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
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
                    value_41 = _roots.keep(local_t2p_l10003_0da41068ed_21)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_45)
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
                value_47 = local_t2p_l10002_2b67838b50_17.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9985_2ad50a3b7a_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9986_6f12282526_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9987_209f6dc9d6_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9988_6017defe51_3.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9989_e94dbf540a_4.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9990_bc93a18985_5.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9991_488c03e9bc_6.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l9992_f3d16de50a_7.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l9993_4e3a1dcb6f_8.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l9994_cd6e6e572f_9.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l9995_17e9e7bcae_10.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l9996_1d63bb1be5_11.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l9997_daba96127b_12.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l9998_f4bca07cb5_13.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l9999_fb13b37a78_14.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l10000_3951375c97_15.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l10001_5cbef794c0_16.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                def value_83(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_30394_30_067f0b8e86(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_84 = capture0.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture1.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture2.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture3.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture4.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture5.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture6.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture7.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture8.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture9.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture10.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture11.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture12.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture13.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture14.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture15.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture16.get()
                        value_117 = _Cell(value_116)
                        return value_83(value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_30394_30_067f0b8e86, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_30394_30_067f0b8e86), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_118 = _roots.keep(value_83(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82))
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_119)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_7b5a36285b = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_7b5a36285b(state, local_t2p_l10044_0147d2bc39_0, local_t2p_l10045_3c020dd5ae_1, local_t2p_l10046_15bb79c92c_2, local_t2p_l10047_e9a9f9acf2_3, local_t2p_l10048_34227b4409_4, local_t2p_l10049_b29f10557d_5, local_t2p_l10050_caefdeb1ee_6, local_t2p_l10051_1986c1f516_7, local_t2p_l10052_b3efc1dc29_8, local_t2p_l10053_accee6344c_9, local_t2p_l10054_81b3251ffa_10, local_t2p_l10055_98ac1dc868_11, local_t2p_l10056_10b24b0aeb_12, local_t2p_l10057_aaa245ad91_13, local_t2p_l10058_6f5fa236f3_14, local_t2p_l10059_bd63c5ea94_15, local_t2p_l10060_9b14105fde_16, local_t2p_l10061_77493b54d2_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_7b5a36285b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_7b5a36285b, unit_2f7e39581062, unit_978244ecfe9e, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_7b5a36285b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_7b5a36285b = True
    with state._heap.frame(state, (local_t2p_l10044_0147d2bc39_0, local_t2p_l10045_3c020dd5ae_1, local_t2p_l10046_15bb79c92c_2, local_t2p_l10047_e9a9f9acf2_3, local_t2p_l10048_34227b4409_4, local_t2p_l10049_b29f10557d_5, local_t2p_l10050_caefdeb1ee_6, local_t2p_l10051_1986c1f516_7, local_t2p_l10052_b3efc1dc29_8, local_t2p_l10053_accee6344c_9, local_t2p_l10054_81b3251ffa_10, local_t2p_l10055_98ac1dc868_11, local_t2p_l10056_10b24b0aeb_12, local_t2p_l10057_aaa245ad91_13, local_t2p_l10058_6f5fa236f3_14, local_t2p_l10059_bd63c5ea94_15, local_t2p_l10060_9b14105fde_16, local_t2p_l10061_77493b54d2_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10061_77493b54d2_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l10061_77493b54d2_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l10044_0147d2bc39_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l10045_3c020dd5ae_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l10046_15bb79c92c_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l10047_e9a9f9acf2_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l10048_34227b4409_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l10049_b29f10557d_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l10050_caefdeb1ee_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l10051_1986c1f516_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l10052_b3efc1dc29_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l10053_accee6344c_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l10054_81b3251ffa_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l10055_98ac1dc868_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l10056_10b24b0aeb_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l10057_aaa245ad91_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l10058_6f5fa236f3_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l10059_bd63c5ea94_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l10060_9b14105fde_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_30_6aa9afc5d6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_30_6aa9afc5d6, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_30_6aa9afc5d6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l10061_77493b54d2_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l10044_0147d2bc39_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l10045_3c020dd5ae_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l10046_15bb79c92c_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l10047_e9a9f9acf2_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l10048_34227b4409_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l10049_b29f10557d_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l10050_caefdeb1ee_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l10051_1986c1f516_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l10052_b3efc1dc29_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l10053_accee6344c_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l10054_81b3251ffa_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l10055_98ac1dc868_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l10056_10b24b0aeb_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l10057_aaa245ad91_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l10058_6f5fa236f3_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l10059_bd63c5ea94_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l10060_9b14105fde_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_30394_30_6b28a05599(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_30394_30_6b28a05599, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_30394_30_6b28a05599), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_93e329218e = False
def fn_boot_1_script_src_mjs_t2p_async_33169_33_93e329218e(state, local_t2p_l11036_3a4614711d_0, local_t2p_l11037_8159bb323f_1, local_t2p_l11038_0c7829fa62_2, local_t2p_l11039_9a98a6e633_3, local_t2p_l11040_077d0e86d2_4, local_t2p_l11041_00b1f4dcf1_5, local_t2p_l11042_2173e317d3_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33169_33_93e329218e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_93e329218e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_93e329218e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_93e329218e = True
    with state._heap.frame(state, (local_t2p_l11036_3a4614711d_0, local_t2p_l11037_8159bb323f_1, local_t2p_l11038_0c7829fa62_2, local_t2p_l11039_9a98a6e633_3, local_t2p_l11040_077d0e86d2_4, local_t2p_l11041_00b1f4dcf1_5, local_t2p_l11042_2173e317d3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11042_2173e317d3_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_9, value_11)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_9794c806b2 = False
def fn_boot_1_script_src_mjs_t2p_async_33636_34_9794c806b2(state, local_t2p_l11501_4ed10aa6af_0, local_t2p_l11502_791eef26b2_1, local_t2p_l11503_649721119b_2, local_t2p_l11504_1204fa58c3_3, local_t2p_l11505_28117b3395_4, local_t2p_l11506_c1d948c179_5, local_t2p_l11507_8185303feb_6, local_t2p_l11508_67abf8d2c8_7, local_t2p_l11509_fe362be46b_8, local_t2p_l11510_775548c32c_9, local_t2p_l11511_670e1e6fe8_10, local_t2p_l11512_305110dab0_11, local_t2p_l11513_d3c3cddca9_12, local_t2p_l11514_f74a649263_13, local_t2p_l11515_aed7c3c74e_14, local_t2p_l11516_2b0df11755_15, local_t2p_l11517_14015fcfcc_16, local_t2p_l11518_0849ab473f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_34_9794c806b2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_9794c806b2, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_9794c806b2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_9794c806b2 = True
    with state._heap.frame(state, (local_t2p_l11501_4ed10aa6af_0, local_t2p_l11502_791eef26b2_1, local_t2p_l11503_649721119b_2, local_t2p_l11504_1204fa58c3_3, local_t2p_l11505_28117b3395_4, local_t2p_l11506_c1d948c179_5, local_t2p_l11507_8185303feb_6, local_t2p_l11508_67abf8d2c8_7, local_t2p_l11509_fe362be46b_8, local_t2p_l11510_775548c32c_9, local_t2p_l11511_670e1e6fe8_10, local_t2p_l11512_305110dab0_11, local_t2p_l11513_d3c3cddca9_12, local_t2p_l11514_f74a649263_13, local_t2p_l11515_aed7c3c74e_14, local_t2p_l11516_2b0df11755_15, local_t2p_l11517_14015fcfcc_16, local_t2p_l11518_0849ab473f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11518_0849ab473f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_20)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_5cdf932140 = False
def fn_boot_1_script_src_mjs_t2p_async_33636_34_5cdf932140(state, local_t2p_l11519_e9b41d691f_0, local_t2p_l11520_2986a80be5_1, local_t2p_l11521_1cb59576fb_2, local_t2p_l11522_4007df3b7d_3, local_t2p_l11523_8919de7ffd_4, local_t2p_l11524_7101f35bd4_5, local_t2p_l11525_fcc23e424d_6, local_t2p_l11526_7b36e96db3_7, local_t2p_l11527_0e39bdcac6_8, local_t2p_l11528_06f7a18988_9, local_t2p_l11529_01d4d17016_10, local_t2p_l11530_e64afa81c5_11, local_t2p_l11531_1dc2e7cdf2_12, local_t2p_l11532_d5d8bec13b_13, local_t2p_l11533_045e832745_14, local_t2p_l11534_79018303e1_15, local_t2p_l11535_5b0f739e66_16, local_t2p_l11536_e4c1e87048_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_34_5cdf932140"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_5cdf932140, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_5cdf932140:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_5cdf932140 = True
    with state._heap.frame(state, (local_t2p_l11519_e9b41d691f_0, local_t2p_l11520_2986a80be5_1, local_t2p_l11521_1cb59576fb_2, local_t2p_l11522_4007df3b7d_3, local_t2p_l11523_8919de7ffd_4, local_t2p_l11524_7101f35bd4_5, local_t2p_l11525_fcc23e424d_6, local_t2p_l11526_7b36e96db3_7, local_t2p_l11527_0e39bdcac6_8, local_t2p_l11528_06f7a18988_9, local_t2p_l11529_01d4d17016_10, local_t2p_l11530_e64afa81c5_11, local_t2p_l11531_1dc2e7cdf2_12, local_t2p_l11532_d5d8bec13b_13, local_t2p_l11533_045e832745_14, local_t2p_l11534_79018303e1_15, local_t2p_l11535_5b0f739e66_16, local_t2p_l11536_e4c1e87048_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11536_e4c1e87048_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l11536_e4c1e87048_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l11519_e9b41d691f_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l11520_2986a80be5_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11521_1cb59576fb_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11522_4007df3b7d_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11523_8919de7ffd_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11524_7101f35bd4_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11525_fcc23e424d_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11526_7b36e96db3_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11527_0e39bdcac6_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11528_06f7a18988_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11529_01d4d17016_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11530_e64afa81c5_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l11531_1dc2e7cdf2_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11532_d5d8bec13b_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11533_045e832745_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11534_79018303e1_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11535_5b0f739e66_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_33636_34_9794c806b2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_33636_34_9794c806b2, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_33636_34_9794c806b2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_9031e5f56a = False
def fn_boot_1_script_src_mjs_t2p_async_33636_34_9031e5f56a(state, local_t2p_l11577_2bedff8602_0, local_t2p_l11578_4a6c659575_1, local_t2p_l11579_cb44047d7e_2, local_t2p_l11580_8ffaedf1d2_3, local_t2p_l11581_c486da6ac1_4, local_t2p_l11582_3a90e031b3_5, local_t2p_l11583_87de44ba30_6, local_t2p_l11584_50b713906a_7, local_t2p_l11585_aa484b328b_8, local_t2p_l11586_42af35d011_9, local_t2p_l11587_31e17f209e_10, local_t2p_l11588_8f112fa6c8_11, local_t2p_l11589_c286e64a65_12, local_t2p_l11590_582224ff47_13, local_t2p_l11591_79298681d6_14, local_t2p_l11592_f0100946c0_15, local_t2p_l11593_fd3017cd41_16, local_t2p_l11594_4bcd150dbe_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_34_9031e5f56a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_9031e5f56a, unit_757fa30fdc3a, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_9031e5f56a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_9031e5f56a = True
    with state._heap.frame(state, (local_t2p_l11577_2bedff8602_0, local_t2p_l11578_4a6c659575_1, local_t2p_l11579_cb44047d7e_2, local_t2p_l11580_8ffaedf1d2_3, local_t2p_l11581_c486da6ac1_4, local_t2p_l11582_3a90e031b3_5, local_t2p_l11583_87de44ba30_6, local_t2p_l11584_50b713906a_7, local_t2p_l11585_aa484b328b_8, local_t2p_l11586_42af35d011_9, local_t2p_l11587_31e17f209e_10, local_t2p_l11588_8f112fa6c8_11, local_t2p_l11589_c286e64a65_12, local_t2p_l11590_582224ff47_13, local_t2p_l11591_79298681d6_14, local_t2p_l11592_f0100946c0_15, local_t2p_l11593_fd3017cd41_16, local_t2p_l11594_4bcd150dbe_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11594_4bcd150dbe_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l11594_4bcd150dbe_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l11577_2bedff8602_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l11578_4a6c659575_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11579_cb44047d7e_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11580_8ffaedf1d2_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11581_c486da6ac1_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11582_3a90e031b3_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11583_87de44ba30_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11584_50b713906a_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11585_aa484b328b_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11586_42af35d011_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11587_31e17f209e_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11588_8f112fa6c8_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l11589_c286e64a65_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11590_582224ff47_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11591_79298681d6_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11592_f0100946c0_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11593_fd3017cd41_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_33636_34_7296fe86c7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_33636_34_7296fe86c7, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_33636_34_7296fe86c7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_8ac03869ed = False
def fn_boot_1_script_src_mjs_t2p_async_35055_35_8ac03869ed(state, local_t2p_l12213_76b1ed3d9d_0, local_t2p_l12214_3f7ec46b4c_1, local_t2p_l12215_7fc790d257_2, local_t2p_l12216_164c5a9cd2_3, local_t2p_l12217_a4ec3dd70e_4, local_t2p_l12218_fdbfb9fa80_5, local_t2p_l12219_81667d5b06_6, local_t2p_l12220_95d8b59cb4_7, local_t2p_l12221_5880848de4_8) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35055_35_8ac03869ed"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_8ac03869ed, unit_72981a21d3ff, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_8ac03869ed:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_8ac03869ed = True
    with state._heap.frame(state, (local_t2p_l12213_76b1ed3d9d_0, local_t2p_l12214_3f7ec46b4c_1, local_t2p_l12215_7fc790d257_2, local_t2p_l12216_164c5a9cd2_3, local_t2p_l12217_a4ec3dd70e_4, local_t2p_l12218_fdbfb9fa80_5, local_t2p_l12219_81667d5b06_6, local_t2p_l12220_95d8b59cb4_7, local_t2p_l12221_5880848de4_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l12221_5880848de4_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l12221_5880848de4_8.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l12222_49f1e74a0f_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l12222_49f1e74a0f_14)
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
                        value_16 = local_t2p_l12222_49f1e74a0f_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "arriveChunk"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l12223_d7b200a286_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l12223_d7b200a286_21)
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
                        value_23 = local_t2p_l12222_49f1e74a0f_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l12223_d7b200a286_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l12224_54a6e3ccb1_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l12224_54a6e3ccb1_27)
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
                    value_29 = local_t2p_l12224_54a6e3ccb1_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l12222_49f1e74a0f_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l12223_d7b200a286_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l12216_164c5a9cd2_3.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l12221_5880848de4_8.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("dependency_35061")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l12217_a4ec3dd70e_4.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l12218_fdbfb9fa80_5.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_38, value_43, value_47, value_51], 4))
                            local_t2p_l12225_0cb7801a72_52 = _roots.bind(_Cell(value_52))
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
                        value_54 = _roots.keep(local_t2p_l12225_0cb7801a72_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_11, value_59)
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
                value_61 = local_t2p_l12221_5880848de4_8.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l12213_76b1ed3d9d_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l12214_3f7ec46b4c_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l12215_7fc790d257_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l12216_164c5a9cd2_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l12217_a4ec3dd70e_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l12218_fdbfb9fa80_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l12219_81667d5b06_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l12220_95d8b59cb4_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                def value_79(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_35055_35_9a847dee66(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_80 = capture0.get()
                        value_81 = _storage._copy_e18b50ad06c684(value_80, True)
                        value_82 = _Cell(value_81)
                        value_83 = capture1.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture2.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture3.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture4.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture5.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture6.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture7.get()
                        value_96 = _Cell(value_95)
                        return value_79(value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_35055_35_9a847dee66, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_35055_35_9a847dee66), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_97 = _roots.keep(value_79(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78))
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_98)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_987c535a99 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_987c535a99(state, local_t2p_l12592_54362c9a01_0, local_t2p_l12593_add1819249_1, local_t2p_l12594_5a1306a6b9_2, local_t2p_l12595_1feaa7c32b_3, local_t2p_l12596_297ae473bc_4, local_t2p_l12597_326abd9925_5, local_t2p_l12598_0d0a13af25_6, local_t2p_l12599_f3b6bb2878_7, local_t2p_l12600_4789af59f5_8, local_t2p_l12601_2faf09463c_9, local_t2p_l12602_4de5c12274_10, local_t2p_l12603_017f1282fa_11, local_t2p_l12604_5d06d4b81f_12, local_t2p_l12605_976f5cfeba_13, local_t2p_l12606_19c632e91e_14, local_t2p_l12607_0fc4d01365_15, local_t2p_l12608_88f0efa49b_16, local_t2p_l12609_a3295a0a56_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_987c535a99"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_987c535a99, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_987c535a99:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_987c535a99 = True
    with state._heap.frame(state, (local_t2p_l12592_54362c9a01_0, local_t2p_l12593_add1819249_1, local_t2p_l12594_5a1306a6b9_2, local_t2p_l12595_1feaa7c32b_3, local_t2p_l12596_297ae473bc_4, local_t2p_l12597_326abd9925_5, local_t2p_l12598_0d0a13af25_6, local_t2p_l12599_f3b6bb2878_7, local_t2p_l12600_4789af59f5_8, local_t2p_l12601_2faf09463c_9, local_t2p_l12602_4de5c12274_10, local_t2p_l12603_017f1282fa_11, local_t2p_l12604_5d06d4b81f_12, local_t2p_l12605_976f5cfeba_13, local_t2p_l12606_19c632e91e_14, local_t2p_l12607_0fc4d01365_15, local_t2p_l12608_88f0efa49b_16, local_t2p_l12609_a3295a0a56_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12609_a3295a0a56_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("url_34558")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12609_a3295a0a56_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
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
                value_27 = local_t2p_l12609_a3295a0a56_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12592_54362c9a01_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l12593_add1819249_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12594_5a1306a6b9_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12595_1feaa7c32b_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12596_297ae473bc_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12597_326abd9925_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12598_0d0a13af25_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12599_f3b6bb2878_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12600_4789af59f5_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12601_2faf09463c_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12602_4de5c12274_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12603_017f1282fa_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12604_5d06d4b81f_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12605_976f5cfeba_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12606_19c632e91e_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12607_0fc4d01365_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12608_88f0efa49b_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_34213_34_523809b8c5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_34213_34_523809b8c5, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_34213_34_523809b8c5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_d1b9e25411 = False
def fn_boot_1_script_src_mjs_t2p_async_35315_35_d1b9e25411(state, local_t2p_l13341_18c0cccd94_0, local_t2p_l13342_5f4c2ede2d_1, local_t2p_l13343_4232323cb2_2, local_t2p_l13344_f6bff8bf0e_3, local_t2p_l13345_5ca2ac2146_4, local_t2p_l13346_c0856bbc63_5, local_t2p_l13347_5e6f45cf38_6, local_t2p_l13348_a2c4e0643d_7, local_t2p_l13349_3f73b07fd7_8, local_t2p_l13350_42cf22c0e2_9, local_t2p_l13351_6185d180db_10, local_t2p_l13352_1783dfb4a7_11, local_t2p_l13353_36c7c9a082_12, local_t2p_l13354_8a16c11aa0_13, local_t2p_l13355_0300648e01_14, local_t2p_l13356_13423312eb_15, local_t2p_l13357_09bc4e6e2f_16, local_t2p_l13358_d7bb6e2dee_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35315_35_d1b9e25411"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_d1b9e25411, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_d1b9e25411:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_d1b9e25411 = True
    with state._heap.frame(state, (local_t2p_l13341_18c0cccd94_0, local_t2p_l13342_5f4c2ede2d_1, local_t2p_l13343_4232323cb2_2, local_t2p_l13344_f6bff8bf0e_3, local_t2p_l13345_5ca2ac2146_4, local_t2p_l13346_c0856bbc63_5, local_t2p_l13347_5e6f45cf38_6, local_t2p_l13348_a2c4e0643d_7, local_t2p_l13349_3f73b07fd7_8, local_t2p_l13350_42cf22c0e2_9, local_t2p_l13351_6185d180db_10, local_t2p_l13352_1783dfb4a7_11, local_t2p_l13353_36c7c9a082_12, local_t2p_l13354_8a16c11aa0_13, local_t2p_l13355_0300648e01_14, local_t2p_l13356_13423312eb_15, local_t2p_l13357_09bc4e6e2f_16, local_t2p_l13358_d7bb6e2dee_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13358_d7bb6e2dee_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("fileNames_35336")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13358_d7bb6e2dee_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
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
                value_27 = local_t2p_l13358_d7bb6e2dee_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13341_18c0cccd94_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13342_5f4c2ede2d_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13343_4232323cb2_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13344_f6bff8bf0e_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13345_5ca2ac2146_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13346_c0856bbc63_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13347_5e6f45cf38_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13348_a2c4e0643d_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13349_3f73b07fd7_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13350_42cf22c0e2_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13351_6185d180db_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13352_1783dfb4a7_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13353_36c7c9a082_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13354_8a16c11aa0_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13355_0300648e01_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13356_13423312eb_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13357_09bc4e6e2f_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35315_35_a891280f00(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35315_35_a891280f00, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35315_35_a891280f00), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_4263d94a89 = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_4263d94a89(state, local_t2p_l13578_ae0ab6e1e1_0, local_t2p_l13579_610a92c32c_1, local_t2p_l13580_c24fb2a759_2, local_t2p_l13581_0fdb727a0e_3, local_t2p_l13582_1503a90ed0_4, local_t2p_l13583_639af6eb9a_5, local_t2p_l13584_2b50c4db9e_6, local_t2p_l13585_3cd33ed7b0_7, local_t2p_l13586_4366755081_8, local_t2p_l13587_a0d98c9a07_9, local_t2p_l13588_d117da81c6_10, local_t2p_l13589_7552e11329_11, local_t2p_l13590_f75b1c5fb8_12, local_t2p_l13591_45b119a7f0_13, local_t2p_l13592_c2a62cc7f0_14, local_t2p_l13593_d7aaf21935_15, local_t2p_l13594_32a2044661_16, local_t2p_l13595_412819fe0d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_4263d94a89"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_4263d94a89, unit_2a1fc5025fbf, unit_35b2ee1751ba, unit_51fda80c043a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_4263d94a89:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_4263d94a89 = True
    with state._heap.frame(state, (local_t2p_l13578_ae0ab6e1e1_0, local_t2p_l13579_610a92c32c_1, local_t2p_l13580_c24fb2a759_2, local_t2p_l13581_0fdb727a0e_3, local_t2p_l13582_1503a90ed0_4, local_t2p_l13583_639af6eb9a_5, local_t2p_l13584_2b50c4db9e_6, local_t2p_l13585_3cd33ed7b0_7, local_t2p_l13586_4366755081_8, local_t2p_l13587_a0d98c9a07_9, local_t2p_l13588_d117da81c6_10, local_t2p_l13589_7552e11329_11, local_t2p_l13590_f75b1c5fb8_12, local_t2p_l13591_45b119a7f0_13, local_t2p_l13592_c2a62cc7f0_14, local_t2p_l13593_d7aaf21935_15, local_t2p_l13594_32a2044661_16, local_t2p_l13595_412819fe0d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13595_412819fe0d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l13595_412819fe0d_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l13596_681f171020_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l13596_681f171020_23)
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
                        value_25 = local_t2p_l13596_681f171020_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "recordingImportError"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l13597_ffa1381893_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l13597_ffa1381893_30)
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
                        value_32 = local_t2p_l13596_681f171020_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l13597_ffa1381893_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l13598_fd85430155_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l13598_fd85430155_36)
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
                    value_38 = local_t2p_l13598_fd85430155_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l13596_681f171020_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l13597_ffa1381893_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l13595_412819fe0d_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("id_35951")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(0.0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l13595_412819fe0d_17.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l13595_412819fe0d_17.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("id_35951")
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_56, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l13595_412819fe0d_17.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell("row_36075")
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_61, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l13578_ae0ab6e1e1_0.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            def value_67(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5):
                                    return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_arrow_36_70d090ff37(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_68 = capture0.get()
                                    value_69 = _storage._copy_e18b50ad06c684(value_68, True)
                                    value_70 = _Cell(value_69)
                                    value_71 = capture1.get()
                                    value_72 = _Cell(value_71)
                                    value_73 = capture2.get()
                                    value_74 = _Cell(value_73)
                                    value_75 = capture3.get()
                                    value_76 = _Cell(value_75)
                                    return value_67(value_70, value_72, value_74, value_76)
                                return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_arrow_36_70d090ff37, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_arrow_36_70d090ff37), (state, capture0, capture1, capture2, capture3,))
                            value_77 = _roots.keep(value_67(value_54, value_59, value_64, value_66))
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_49, value_50, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _roots.keep(_Vector([value_48, value_80], 2))
                            local_t2p_l13599_b177ed0a5f_81 = _roots.bind(_Cell(value_81))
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
                        value_83 = _roots.keep(local_t2p_l13599_b177ed0a5f_81)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = value_86
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_88)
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
                value_90 = local_t2p_l13595_412819fe0d_17.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l13578_ae0ab6e1e1_0.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l13579_610a92c32c_1.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l13580_c24fb2a759_2.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l13581_0fdb727a0e_3.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l13582_1503a90ed0_4.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l13583_639af6eb9a_5.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l13584_2b50c4db9e_6.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l13585_3cd33ed7b0_7.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l13586_4366755081_8.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l13587_a0d98c9a07_9.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l13588_d117da81c6_10.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l13589_7552e11329_11.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l13590_f75b1c5fb8_12.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l13591_45b119a7f0_13.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l13592_c2a62cc7f0_14.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l13593_d7aaf21935_15.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l13594_32a2044661_16.get()
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                def value_126(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_35927_36_05e042c5a3(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_127 = capture0.get()
                        value_128 = _Cell(value_127)
                        value_129 = capture1.get()
                        value_130 = _Cell(value_129)
                        value_131 = capture2.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture3.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture4.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture5.get()
                        value_138 = _Cell(value_137)
                        value_139 = capture6.get()
                        value_140 = _Cell(value_139)
                        value_141 = capture7.get()
                        value_142 = _Cell(value_141)
                        value_143 = capture8.get()
                        value_144 = _Cell(value_143)
                        value_145 = capture9.get()
                        value_146 = _Cell(value_145)
                        value_147 = capture10.get()
                        value_148 = _Cell(value_147)
                        value_149 = capture11.get()
                        value_150 = _Cell(value_149)
                        value_151 = capture12.get()
                        value_152 = _Cell(value_151)
                        value_153 = capture13.get()
                        value_154 = _Cell(value_153)
                        value_155 = capture14.get()
                        value_156 = _Cell(value_155)
                        value_157 = capture15.get()
                        value_158 = _Cell(value_157)
                        value_159 = capture16.get()
                        value_160 = _Cell(value_159)
                        return value_126(value_128, value_130, value_132, value_134, value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_35927_36_05e042c5a3, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_35927_36_05e042c5a3), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_161 = _roots.keep(value_126(value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125))
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_91, value_162)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_7b56adfc94 = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_7b56adfc94(state, local_t2p_l13695_495e83068c_0, local_t2p_l13696_00409f0227_1, local_t2p_l13697_8a07e136b2_2, local_t2p_l13698_52ebf1210d_3, local_t2p_l13699_aaf95d29d5_4, local_t2p_l13700_85e05d1045_5, local_t2p_l13701_ed2c3cf71e_6, local_t2p_l13702_b4b00e12da_7, local_t2p_l13703_72b1f920ce_8, local_t2p_l13704_de5569e9d5_9, local_t2p_l13705_449fb7881a_10, local_t2p_l13706_a69fad5ba0_11, local_t2p_l13707_777f3f462b_12, local_t2p_l13708_fb5cf3c3a3_13, local_t2p_l13709_b99b901a37_14, local_t2p_l13710_11641fe703_15, local_t2p_l13711_6b678f1879_16, local_t2p_l13712_1853ca4193_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_7b56adfc94"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_7b56adfc94, unit_37e901b13eb8, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_7b56adfc94:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_7b56adfc94 = True
    with state._heap.frame(state, (local_t2p_l13695_495e83068c_0, local_t2p_l13696_00409f0227_1, local_t2p_l13697_8a07e136b2_2, local_t2p_l13698_52ebf1210d_3, local_t2p_l13699_aaf95d29d5_4, local_t2p_l13700_85e05d1045_5, local_t2p_l13701_ed2c3cf71e_6, local_t2p_l13702_b4b00e12da_7, local_t2p_l13703_72b1f920ce_8, local_t2p_l13704_de5569e9d5_9, local_t2p_l13705_449fb7881a_10, local_t2p_l13706_a69fad5ba0_11, local_t2p_l13707_777f3f462b_12, local_t2p_l13708_fb5cf3c3a3_13, local_t2p_l13709_b99b901a37_14, local_t2p_l13710_11641fe703_15, local_t2p_l13711_6b678f1879_16, local_t2p_l13712_1853ca4193_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13712_1853ca4193_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l13712_1853ca4193_17.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("factories")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l13713_80640aa5a5_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l13713_80640aa5a5_26)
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
                                value_28 = local_t2p_l13713_80640aa5a5_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = "has"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l13714_fbf39d31eb_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l13714_fbf39d31eb_33)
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
                                value_35 = local_t2p_l13713_80640aa5a5_26
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l13714_fbf39d31eb_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l13715_066364c999_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l13715_066364c999_39)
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
                            value_41 = local_t2p_l13715_066364c999_39
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l13713_80640aa5a5_26
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l13714_fbf39d31eb_33
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l13712_1853ca4193_17.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("id_35951")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _roots.keep(_Vector([value_51], 1))
                                    local_t2p_l13716_0379b99692_52 = _roots.bind(_Cell(value_52))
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
                                value_54 = _roots.keep(local_t2p_l13716_0379b99692_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = value_57
                        local_t2p_l13717_473fee1bd9_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l13717_473fee1bd9_58)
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
                    value_60 = local_t2p_l13717_473fee1bd9_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                    if value_62:
                        value_64 = local_t2p_l13717_473fee1bd9_58
                        value_63 = value_64
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l13712_1853ca4193_17.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell("provided")
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l13718_adb033f3ca_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l13718_adb033f3ca_70)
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
                                value_72 = local_t2p_l13718_adb033f3ca_70
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = "has"
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_73, value_76)
                                _stmt_stack[-1].append(value_77)
                                local_t2p_l13719_4aa95c4d8c_77 = value_77
                                _roots.scopes[-1].append(local_t2p_l13719_4aa95c4d8c_77)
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
                                value_79 = local_t2p_l13718_adb033f3ca_70
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l13719_4aa95c4d8c_77
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_80, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l13720_e93d9237da_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l13720_e93d9237da_83)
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
                            value_85 = local_t2p_l13720_e93d9237da_83
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l13718_adb033f3ca_70
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l13719_4aa95c4d8c_77
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l13712_1853ca4193_17.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("id_35951")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_92, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _roots.keep(_Vector([value_95], 1))
                                    local_t2p_l13721_f987af5993_96 = _roots.bind(_Cell(value_96))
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
                                value_98 = _roots.keep(local_t2p_l13721_f987af5993_96)
                                value_99 = value_98
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_86, value_88, value_90, value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = value_101
                        value_63 = value_102
                    value_103 = _roots.keep(value_63)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_104)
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
                value_106 = local_t2p_l13712_1853ca4193_17.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l13695_495e83068c_0.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l13696_00409f0227_1.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l13697_8a07e136b2_2.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l13698_52ebf1210d_3.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l13699_aaf95d29d5_4.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l13700_85e05d1045_5.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l13701_ed2c3cf71e_6.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l13702_b4b00e12da_7.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l13703_72b1f920ce_8.get()
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l13704_de5569e9d5_9.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l13705_449fb7881a_10.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = local_t2p_l13706_a69fad5ba0_11.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l13707_777f3f462b_12.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l13708_fb5cf3c3a3_13.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l13709_b99b901a37_14.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = local_t2p_l13710_11641fe703_15.get()
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = local_t2p_l13711_6b678f1879_16.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                def value_142(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_35927_36_a50a1306a6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_143 = capture0.get()
                        value_144 = _Cell(value_143)
                        value_145 = capture1.get()
                        value_146 = _Cell(value_145)
                        value_147 = capture2.get()
                        value_148 = _Cell(value_147)
                        value_149 = capture3.get()
                        value_150 = _Cell(value_149)
                        value_151 = capture4.get()
                        value_152 = _Cell(value_151)
                        value_153 = capture5.get()
                        value_154 = _Cell(value_153)
                        value_155 = capture6.get()
                        value_156 = _Cell(value_155)
                        value_157 = capture7.get()
                        value_158 = _Cell(value_157)
                        value_159 = capture8.get()
                        value_160 = _Cell(value_159)
                        value_161 = capture9.get()
                        value_162 = _Cell(value_161)
                        value_163 = capture10.get()
                        value_164 = _Cell(value_163)
                        value_165 = capture11.get()
                        value_166 = _Cell(value_165)
                        value_167 = capture12.get()
                        value_168 = _Cell(value_167)
                        value_169 = capture13.get()
                        value_170 = _Cell(value_169)
                        value_171 = capture14.get()
                        value_172 = _Cell(value_171)
                        value_173 = capture15.get()
                        value_174 = _Cell(value_173)
                        value_175 = capture16.get()
                        value_176 = _Cell(value_175)
                        return value_142(value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168, value_170, value_172, value_174, value_176)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_35927_36_a50a1306a6, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_35927_36_a50a1306a6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_177 = _roots.keep(value_142(value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139, value_141))
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_107, value_178)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_9c6d7840e2 = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_9c6d7840e2(state, local_t2p_l13794_9cfbf92509_0, local_t2p_l13795_2f654122fc_1, local_t2p_l13796_e6f14c28ad_2, local_t2p_l13797_1899d2e72b_3, local_t2p_l13798_dedad6e088_4, local_t2p_l13799_7ffec9dad7_5, local_t2p_l13800_b74a344647_6, local_t2p_l13801_e7f1e00d7e_7, local_t2p_l13802_0eb1687414_8, local_t2p_l13803_65da5d14c9_9, local_t2p_l13804_c3ad8fd63c_10, local_t2p_l13805_9dd9d26695_11, local_t2p_l13806_4bcdba1466_12, local_t2p_l13807_a68ccb41d1_13, local_t2p_l13808_b744b7a432_14, local_t2p_l13809_c4a2948547_15, local_t2p_l13810_560ce2b7ce_16, local_t2p_l13811_d166475741_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_9c6d7840e2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_9c6d7840e2, unit_72981a21d3ff, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_9c6d7840e2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_9c6d7840e2 = True
    with state._heap.frame(state, (local_t2p_l13794_9cfbf92509_0, local_t2p_l13795_2f654122fc_1, local_t2p_l13796_e6f14c28ad_2, local_t2p_l13797_1899d2e72b_3, local_t2p_l13798_dedad6e088_4, local_t2p_l13799_7ffec9dad7_5, local_t2p_l13800_b74a344647_6, local_t2p_l13801_e7f1e00d7e_7, local_t2p_l13802_0eb1687414_8, local_t2p_l13803_65da5d14c9_9, local_t2p_l13804_c3ad8fd63c_10, local_t2p_l13805_9dd9d26695_11, local_t2p_l13806_4bcdba1466_12, local_t2p_l13807_a68ccb41d1_13, local_t2p_l13808_b744b7a432_14, local_t2p_l13809_c4a2948547_15, local_t2p_l13810_560ce2b7ce_16, local_t2p_l13811_d166475741_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13811_d166475741_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l13811_d166475741_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("graphRows")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l13812_8e88ee3560_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l13812_8e88ee3560_26)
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
                        value_28 = local_t2p_l13812_8e88ee3560_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "get"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l13813_e136e6fc27_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l13813_e136e6fc27_33)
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
                        value_35 = local_t2p_l13812_8e88ee3560_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l13813_e136e6fc27_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l13814_4aeb96bf14_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l13814_4aeb96bf14_39)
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
                    value_41 = local_t2p_l13814_4aeb96bf14_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l13812_8e88ee3560_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l13813_e136e6fc27_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l13811_d166475741_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id_35951")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l13815_bf1606094d_52 = _roots.bind(_Cell(value_52))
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
                        value_54 = _roots.keep(local_t2p_l13815_bf1606094d_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_59)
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
                value_61 = local_t2p_l13811_d166475741_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l13794_9cfbf92509_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l13795_2f654122fc_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l13796_e6f14c28ad_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l13797_1899d2e72b_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l13798_dedad6e088_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l13799_7ffec9dad7_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l13800_b74a344647_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l13801_e7f1e00d7e_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l13802_0eb1687414_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l13803_65da5d14c9_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l13804_c3ad8fd63c_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l13805_9dd9d26695_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l13806_4bcdba1466_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l13807_a68ccb41d1_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l13808_b744b7a432_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l13809_c4a2948547_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l13810_560ce2b7ce_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_35927_36_b27bf2102e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_98 = capture0.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture1.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture2.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture3.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture4.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture5.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture6.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture7.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture8.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture9.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture10.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture11.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture12.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture13.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture14.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture15.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture16.get()
                        value_131 = _Cell(value_130)
                        return value_97(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_35927_36_b27bf2102e, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_35927_36_b27bf2102e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_132 = _roots.keep(value_97(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96))
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_133)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_578344841c = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_578344841c(state, local_t2p_l13816_d1613ebccc_0, local_t2p_l13817_7812508cfe_1, local_t2p_l13818_39cf0b450e_2, local_t2p_l13819_3ee0b04969_3, local_t2p_l13820_8bddf40a77_4, local_t2p_l13821_eea3d3257e_5, local_t2p_l13822_87deca1ba0_6, local_t2p_l13823_ec0930ba3b_7, local_t2p_l13824_2ad0fa46bf_8, local_t2p_l13825_696f5f8a56_9, local_t2p_l13826_2048fd221c_10, local_t2p_l13827_bb971d1dbe_11, local_t2p_l13828_cf4f91a034_12, local_t2p_l13829_ea94f51c4a_13, local_t2p_l13830_c21a647e34_14, local_t2p_l13831_d01bb5e401_15, local_t2p_l13832_985353c419_16, local_t2p_l13833_a681bc866c_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_578344841c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_578344841c, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_578344841c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_578344841c = True
    with state._heap.frame(state, (local_t2p_l13816_d1613ebccc_0, local_t2p_l13817_7812508cfe_1, local_t2p_l13818_39cf0b450e_2, local_t2p_l13819_3ee0b04969_3, local_t2p_l13820_8bddf40a77_4, local_t2p_l13821_eea3d3257e_5, local_t2p_l13822_87deca1ba0_6, local_t2p_l13823_ec0930ba3b_7, local_t2p_l13824_2ad0fa46bf_8, local_t2p_l13825_696f5f8a56_9, local_t2p_l13826_2048fd221c_10, local_t2p_l13827_bb971d1dbe_11, local_t2p_l13828_cf4f91a034_12, local_t2p_l13829_ea94f51c4a_13, local_t2p_l13830_c21a647e34_14, local_t2p_l13831_d01bb5e401_15, local_t2p_l13832_985353c419_16, local_t2p_l13833_a681bc866c_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13833_a681bc866c_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l13833_a681bc866c_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_24)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_c35590059f = False
def fn_boot_1_script_src_mjs_t2p_async_36500_36_c35590059f(state, local_t2p_l14290_ed5ac336a6_0, local_t2p_l14291_4c99cccc52_1, local_t2p_l14292_3bb696eaf9_2, local_t2p_l14293_bd52679643_3, local_t2p_l14294_aec904aa9f_4, local_t2p_l14295_2d1a0cfbee_5, local_t2p_l14296_350315d211_6, local_t2p_l14297_4030e8593a_7, local_t2p_l14298_02014de85d_8, local_t2p_l14299_691187fc18_9, local_t2p_l14300_60e974d044_10, local_t2p_l14301_10aeac050f_11, local_t2p_l14302_6aba91ec07_12, local_t2p_l14303_188b3a781b_13, local_t2p_l14304_1e71c09be1_14, local_t2p_l14305_cec815ac6b_15, local_t2p_l14306_94cec0a52e_16, local_t2p_l14307_4889977d52_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36500_36_c35590059f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_c35590059f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_c35590059f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_c35590059f = True
    with state._heap.frame(state, (local_t2p_l14290_ed5ac336a6_0, local_t2p_l14291_4c99cccc52_1, local_t2p_l14292_3bb696eaf9_2, local_t2p_l14293_bd52679643_3, local_t2p_l14294_aec904aa9f_4, local_t2p_l14295_2d1a0cfbee_5, local_t2p_l14296_350315d211_6, local_t2p_l14297_4030e8593a_7, local_t2p_l14298_02014de85d_8, local_t2p_l14299_691187fc18_9, local_t2p_l14300_60e974d044_10, local_t2p_l14301_10aeac050f_11, local_t2p_l14302_6aba91ec07_12, local_t2p_l14303_188b3a781b_13, local_t2p_l14304_1e71c09be1_14, local_t2p_l14305_cec815ac6b_15, local_t2p_l14306_94cec0a52e_16, local_t2p_l14307_4889977d52_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14307_4889977d52_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_22)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36930_37_1917979462 = False
def fn_boot_1_script_src_mjs_t2p_async_36930_37_1917979462(state, local_t2p_l14620_3f64ae9efe_0, local_t2p_l14621_bedf9e02cf_1, local_t2p_l14622_1cace2a5b5_2, local_t2p_l14623_24c0132198_3, local_t2p_l14624_c80c95994b_4, local_t2p_l14625_89d9f1a102_5, local_t2p_l14626_e3e181570a_6, local_t2p_l14627_fe8c27842a_7, local_t2p_l14628_7f8c164553_8, local_t2p_l14629_f3a3291563_9, local_t2p_l14630_f48be5d860_10, local_t2p_l14631_d4ebdd3940_11, local_t2p_l14632_82ed51ca5c_12, local_t2p_l14633_b3415a311a_13, local_t2p_l14634_1eaf281ef6_14, local_t2p_l14635_a1d94cdd76_15, local_t2p_l14636_33f016f5e8_16, local_t2p_l14637_605c7e901b_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36930_37_1917979462"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36930_37_1917979462, unit_2a1fc5025fbf, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36930_37_1917979462:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_36930_37_1917979462 = True
    with state._heap.frame(state, (local_t2p_l14620_3f64ae9efe_0, local_t2p_l14621_bedf9e02cf_1, local_t2p_l14622_1cace2a5b5_2, local_t2p_l14623_24c0132198_3, local_t2p_l14624_c80c95994b_4, local_t2p_l14625_89d9f1a102_5, local_t2p_l14626_e3e181570a_6, local_t2p_l14627_fe8c27842a_7, local_t2p_l14628_7f8c164553_8, local_t2p_l14629_f3a3291563_9, local_t2p_l14630_f48be5d860_10, local_t2p_l14631_d4ebdd3940_11, local_t2p_l14632_82ed51ca5c_12, local_t2p_l14633_b3415a311a_13, local_t2p_l14634_1eaf281ef6_14, local_t2p_l14635_a1d94cdd76_15, local_t2p_l14636_33f016f5e8_16, local_t2p_l14637_605c7e901b_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14637_605c7e901b_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l14637_605c7e901b_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("graphRows")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l14638_8913f33c8d_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l14638_8913f33c8d_26)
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
                        value_28 = local_t2p_l14638_8913f33c8d_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "has"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l14639_33ca743bd5_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l14639_33ca743bd5_33)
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
                        value_35 = local_t2p_l14638_8913f33c8d_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l14639_33ca743bd5_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l14640_963381520f_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l14640_963381520f_39)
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
                    value_41 = local_t2p_l14640_963381520f_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l14638_8913f33c8d_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l14639_33ca743bd5_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l14637_605c7e901b_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id_36951")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l14641_a50fd958d0_52 = _roots.bind(_Cell(value_52))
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
                        value_54 = _roots.keep(local_t2p_l14641_a50fd958d0_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_59)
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
                value_61 = local_t2p_l14637_605c7e901b_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l14620_3f64ae9efe_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l14621_bedf9e02cf_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l14622_1cace2a5b5_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l14623_24c0132198_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l14624_c80c95994b_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l14625_89d9f1a102_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l14626_e3e181570a_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l14627_fe8c27842a_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l14628_7f8c164553_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l14629_f3a3291563_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l14630_f48be5d860_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l14631_d4ebdd3940_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l14632_82ed51ca5c_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l14633_b3415a311a_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l14634_1eaf281ef6_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l14635_a1d94cdd76_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l14636_33f016f5e8_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_36930_37_8fcc8445ed(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_98 = capture0.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture1.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture2.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture3.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture4.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture5.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture6.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture7.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture8.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture9.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture10.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture11.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture12.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture13.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture14.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture15.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture16.get()
                        value_131 = _Cell(value_130)
                        return value_97(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_36930_37_8fcc8445ed, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_36930_37_8fcc8445ed), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_132 = _roots.keep(value_97(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96))
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_133)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_c061794335 = False
def fn_boot_1_script_src_mjs_t2p_async_36930_36_c061794335(state, local_t2p_l14772_84df4e7c61_0, local_t2p_l14773_52441b55dd_1, local_t2p_l14774_aac882e38d_2, local_t2p_l14775_6393b576db_3, local_t2p_l14776_b76f83c7d5_4, local_t2p_l14777_2598c1e9f0_5, local_t2p_l14778_ef531e1f04_6, local_t2p_l14779_e6d1050bfb_7, local_t2p_l14780_b4758cbcd5_8, local_t2p_l14781_88b0aca979_9, local_t2p_l14782_c2c348bd34_10, local_t2p_l14783_98cb52e8b8_11, local_t2p_l14784_ad6ba0bab5_12, local_t2p_l14785_413a997ed6_13, local_t2p_l14786_9c8b6c254e_14, local_t2p_l14787_7a4826b9c8_15, local_t2p_l14788_cf7a82e2ed_16, local_t2p_l14789_77b0b817aa_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36930_36_c061794335"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_c061794335, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_c061794335:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_c061794335 = True
    with state._heap.frame(state, (local_t2p_l14772_84df4e7c61_0, local_t2p_l14773_52441b55dd_1, local_t2p_l14774_aac882e38d_2, local_t2p_l14775_6393b576db_3, local_t2p_l14776_b76f83c7d5_4, local_t2p_l14777_2598c1e9f0_5, local_t2p_l14778_ef531e1f04_6, local_t2p_l14779_e6d1050bfb_7, local_t2p_l14780_b4758cbcd5_8, local_t2p_l14781_88b0aca979_9, local_t2p_l14782_c2c348bd34_10, local_t2p_l14783_98cb52e8b8_11, local_t2p_l14784_ad6ba0bab5_12, local_t2p_l14785_413a997ed6_13, local_t2p_l14786_9c8b6c254e_14, local_t2p_l14787_7a4826b9c8_15, local_t2p_l14788_cf7a82e2ed_16, local_t2p_l14789_77b0b817aa_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14789_77b0b817aa_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l14789_77b0b817aa_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l14772_84df4e7c61_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l14773_52441b55dd_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14774_aac882e38d_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l14775_6393b576db_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14776_b76f83c7d5_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14777_2598c1e9f0_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l14778_ef531e1f04_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l14779_e6d1050bfb_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l14780_b4758cbcd5_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14781_88b0aca979_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14782_c2c348bd34_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14783_98cb52e8b8_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l14784_ad6ba0bab5_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14785_413a997ed6_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14786_9c8b6c254e_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l14787_7a4826b9c8_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l14788_cf7a82e2ed_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_36930_36_9f0f7aaeac(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_36930_36_9f0f7aaeac, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_36930_36_9f0f7aaeac), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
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

_linked_fn_boot_1_script_src_mjs_t2p_ctor_22958____736304fd9b = False
def fn_boot_1_script_src_mjs_t2p_ctor_22958____736304fd9b(state, local_t2p_l15552_97cb0d4bdc_0, local_t2p_l15553_75df12012e_1, local_t2p_l15554_75180effb5_2, local_t2p_l15555_6ebc1d9d1e_3, local_t2p_l15556_06ccc25cc8_4, local_t2p_l15557_2e539a517a_5, local_t2p_l15558_dbf4cc4908_6, local_t2p_l15559_c11a724360_7, local_t2p_l15560_c7b7bef76f_8, local_t2p_l15561_e8e8fdbfa9_9, local_t2p_l15562_fe34888846_10, local_t2p_l15563_2405f0783d_11, local_t2p_l15564_fdcd6d9d9a_12, local_t2p_l15565_ef00ccecc5_13, local_t2p_l15566_7c8a64962c_14, local_t2p_l15567_c907564c51_15, local_t2p_l15568_c20069f296_16, local_t2p_l15569_ce809cf119_17, local_t2p_l15570_4c799580cf_18, local_t2p_l15571_6a43e05818_19):
    "Generated function: fn_boot_1_script_src_mjs_t2p_ctor_22958____736304fd9b"
    global _linked_fn_boot_1_script_src_mjs_t2p_ctor_22958____736304fd9b, unit_232313f05355, unit_35b2ee1751ba, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_757fa30fdc3a, unit_8312887ac02f, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eded15fa1b8d, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_ctor_22958____736304fd9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_ctor_22958____736304fd9b = True
    with state._heap.frame(state, (local_t2p_l15552_97cb0d4bdc_0, local_t2p_l15553_75df12012e_1, local_t2p_l15554_75180effb5_2, local_t2p_l15555_6ebc1d9d1e_3, local_t2p_l15556_06ccc25cc8_4, local_t2p_l15557_2e539a517a_5, local_t2p_l15558_dbf4cc4908_6, local_t2p_l15559_c11a724360_7, local_t2p_l15560_c7b7bef76f_8, local_t2p_l15561_e8e8fdbfa9_9, local_t2p_l15562_fe34888846_10, local_t2p_l15563_2405f0783d_11, local_t2p_l15564_fdcd6d9d9a_12, local_t2p_l15565_ef00ccecc5_13, local_t2p_l15566_7c8a64962c_14, local_t2p_l15567_c907564c51_15, local_t2p_l15568_c20069f296_16, local_t2p_l15569_ce809cf119_17, local_t2p_l15570_4c799580cf_18, local_t2p_l15571_6a43e05818_19,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("version")
                _stmt_stack[-1].append(value_23)
                value_24 = "client"
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_22, value_23, value_26)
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
                value_28 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("manifest")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_29, value_30, value_32)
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
                value_34 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("entries")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_35, value_36, value_38)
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
                value_40 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("loadCache")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("Map")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(True)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = _Vector([], 0)
                        local_t2p_l15572_5dbb13be27_47 = _roots.bind(_Cell(value_47))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l15572_5dbb13be27_47)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_46, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_41, value_42, value_53)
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
                value_55 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("mainRealm")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_56, value_57, value_59)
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
                value_61 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("packageRealms")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_62, value_63, value_65)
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
                value_67 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("installRealmRegistry")
                _stmt_stack[-1].append(value_69)
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_68, value_69, value_71)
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
                value_73 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("replaced")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("Map")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(True)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                with _roots.heap.scope_context:
                    try:
                        value_80 = _Vector([], 0)
                        local_t2p_l15573_7120e4f305_80 = _roots.bind(_Cell(value_80))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = _roots.keep(local_t2p_l15573_7120e4f305_80)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_79, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_74, value_75, value_86)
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
                value_88 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("moduleListeners")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("Set")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                with _roots.heap.scope_context:
                    try:
                        value_95 = _Vector([], 0)
                        local_t2p_l15574_808e9fbf31_95 = _roots.bind(_Cell(value_95))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = _roots.keep(local_t2p_l15574_808e9fbf31_95)
                    value_98 = value_97
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_94, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_89, value_90, value_101)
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
                value_103 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("factories")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("Map")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(True)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                with _roots.heap.scope_context:
                    try:
                        value_110 = _Vector([], 0)
                        local_t2p_l15575_1d7169b332_110 = _roots.bind(_Cell(value_110))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = _roots.keep(local_t2p_l15575_1d7169b332_110)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_109, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_104, value_105, value_116)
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
                value_118 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("provided")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("Map")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(True)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_121, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                with _roots.heap.scope_context:
                    try:
                        value_125 = _Vector([], 0)
                        local_t2p_l15576_da4158affc_125 = _roots.bind(_Cell(value_125))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_127 = _roots.keep(local_t2p_l15576_da4158affc_125)
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_124, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_119, value_120, value_131)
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
                value_133 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("bootstrapIds")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("Set")
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(True)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_136, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                with _roots.heap.scope_context:
                    try:
                        value_140 = _Vector([], 0)
                        local_t2p_l15577_0803651674_140 = _roots.bind(_Cell(value_140))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = _roots.keep(local_t2p_l15577_0803651674_140)
                    value_143 = value_142
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_139, value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_134, value_135, value_146)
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
                value_148 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("staticIds")
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell("Set")
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(True)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_151, value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                with _roots.heap.scope_context:
                    try:
                        value_155 = _Vector([], 0)
                        local_t2p_l15578_ab911418b7_155 = _roots.bind(_Cell(value_155))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_157 = _roots.keep(local_t2p_l15578_ab911418b7_155)
                    value_158 = value_157
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_154, value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_149, value_150, value_161)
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
                value_163 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell("pendingArrival")
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("Map")
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(True)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_166, value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                with _roots.heap.scope_context:
                    try:
                        value_170 = _Vector([], 0)
                        local_t2p_l15579_d42a32ea7a_170 = _roots.bind(_Cell(value_170))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_172 = _roots.keep(local_t2p_l15579_d42a32ea7a_170)
                    value_173 = value_172
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_169, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_164, value_165, value_176)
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
                value_178 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("generations")
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("Map")
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(True)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_181, value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                with _roots.heap.scope_context:
                    try:
                        value_185 = _Vector([], 0)
                        local_t2p_l15580_12603f154d_185 = _roots.bind(_Cell(value_185))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_187 = _roots.keep(local_t2p_l15580_12603f154d_185)
                    value_188 = value_187
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_184, value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_179, value_180, value_191)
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
                value_193 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell("reloadTargets")
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("Map")
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(True)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_196, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                with _roots.heap.scope_context:
                    try:
                        value_200 = _Vector([], 0)
                        local_t2p_l15581_36f2cc3522_200 = _roots.bind(_Cell(value_200))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_202 = _roots.keep(local_t2p_l15581_36f2cc3522_200)
                    value_203 = value_202
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_199, value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_194, value_195, value_206)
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
                value_208 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell("materializing")
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell("Set")
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(True)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_211, value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                with _roots.heap.scope_context:
                    try:
                        value_215 = _Vector([], 0)
                        local_t2p_l15582_9f284d27ad_215 = _roots.bind(_Cell(value_215))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_217 = _roots.keep(local_t2p_l15582_9f284d27ad_215)
                    value_218 = value_217
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_214, value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_209, value_210, value_221)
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
                value_223 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell("graphRows")
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("Map")
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(True)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_226, value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                with _roots.heap.scope_context:
                    try:
                        value_230 = _Vector([], 0)
                        local_t2p_l15583_b19965b3af_230 = _roots.bind(_Cell(value_230))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_232 = _roots.keep(local_t2p_l15583_b19965b3af_230)
                    value_233 = value_232
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_229, value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_224, value_225, value_236)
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
                value_238 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell("resolveAsset")
                _stmt_stack[-1].append(value_240)
                value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_239, value_240, value_242)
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
                value_244 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell("importErrors")
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell("Map")
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(True)
                _stmt_stack[-1].append(value_248)
                value_249 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_247, value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                with _roots.heap.scope_context:
                    try:
                        value_251 = _Vector([], 0)
                        local_t2p_l15584_410cc55f91_251 = _roots.bind(_Cell(value_251))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_253 = _roots.keep(local_t2p_l15584_410cc55f91_251)
                    value_254 = value_253
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_250, value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_245, value_246, value_257)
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
                value_259 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell("failedBundleUrls")
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell("Set")
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(True)
                _stmt_stack[-1].append(value_263)
                value_264 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_262, value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                with _roots.heap.scope_context:
                    try:
                        value_266 = _Vector([], 0)
                        local_t2p_l15585_f06629bcf7_266 = _roots.bind(_Cell(value_266))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_268 = _roots.keep(local_t2p_l15585_f06629bcf7_266)
                    value_269 = value_268
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_265, value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_260, value_261, value_272)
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
                value_274 = local_t2p_l15569_ce809cf119_17.get()
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell("executedBundleUrls")
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell("Set")
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(True)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_277, value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                with _roots.heap.scope_context:
                    try:
                        value_281 = _Vector([], 0)
                        local_t2p_l15586_47ef00d0c9_281 = _roots.bind(_Cell(value_281))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_283 = _roots.keep(local_t2p_l15586_47ef00d0c9_281)
                    value_284 = value_283
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_280, value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_275, value_276, value_287)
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
                value_289 = _Cell("bootstrapId")
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(False)
                _stmt_stack[-1].append(value_290)
                value_291 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_289, value_290)
                _stmt_stack[-1].append(value_291)
                local_t2p_l15587_46e673d9e3_291 = _roots.bind(_Cell(value_291))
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
                value_293 = _Cell("target")
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(False)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_293, value_294)
                _stmt_stack[-1].append(value_295)
                local_t2p_l15588_25cb01dca4_295 = _roots.bind(_Cell(value_295))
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
                value_297 = _Cell("pending")
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell(False)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_297, value_298)
                _stmt_stack[-1].append(value_299)
                local_t2p_l15589_86d1ef4321_299 = value_299
                _roots.scopes[-1].append(local_t2p_l15589_86d1ef4321_299)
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
                    try:
                        value_301 = local_t2p_l15569_ce809cf119_17.get()
                        local_t2p_l15590_1ec01a778a_301 = value_301
                        _roots.scopes[-1].append(local_t2p_l15590_1ec01a778a_301)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_303 = "manifest"
                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                        local_t2p_l15591_4b029512e6_304 = value_304
                        _roots.scopes[-1].append(local_t2p_l15591_4b029512e6_304)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_306 = local_t2p_l15570_4c799580cf_18.get()
                            _stmt_stack[-1].append(value_306)
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = _Cell("manifest")
                            _stmt_stack[-1].append(value_308)
                            value_309 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_307, value_308)
                            _stmt_stack[-1].append(value_309)
                            local_t2p_l15592_1d50abe446_309 = value_309
                            _roots.scopes[-1].append(local_t2p_l15592_1d50abe446_309)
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
                            value_311 = local_t2p_l15590_1ec01a778a_301
                            value_312 = _Cell(value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = local_t2p_l15591_4b029512e6_304
                            value_314 = _Cell(value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = local_t2p_l15592_1d50abe446_309
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = _Cell(True)
                            _stmt_stack[-1].append(value_317)
                            value_318 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_312, value_314, value_316, value_317)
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
                        value_319 = local_t2p_l15592_1d50abe446_309
                        value_320 = value_319
                    value_321 = _roots.keep(value_320)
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
                    try:
                        value_322 = local_t2p_l15569_ce809cf119_17.get()
                        local_t2p_l15593_7d30d4d1b5_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l15593_7d30d4d1b5_322)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_324 = "mainRealm"
                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                        local_t2p_l15594_ca24dac2a1_325 = value_325
                        _roots.scopes[-1].append(local_t2p_l15594_ca24dac2a1_325)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_327 = local_t2p_l15559_c11a724360_7.get()
                            _stmt_stack[-1].append(value_327)
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell(value_329)
                            _stmt_stack[-1].append(value_330)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_331 = local_t2p_l15570_4c799580cf_18.get()
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = _Cell("loadBundle")
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_332, value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = _Cell(value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _roots.keep(_Vector([value_335], 1))
                                    local_t2p_l15595_9ee2677596_336 = _roots.bind(_Cell(value_336))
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
                                value_338 = _roots.keep(local_t2p_l15595_9ee2677596_336)
                                value_339 = value_338
                            value_340 = _Cell(value_339)
                            _stmt_stack[-1].append(value_340)
                            value_341 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_330, value_340)
                            _stmt_stack[-1].append(value_341)
                            local_t2p_l15596_41995d2de0_341 = value_341
                            _roots.scopes[-1].append(local_t2p_l15596_41995d2de0_341)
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
                            value_343 = local_t2p_l15593_7d30d4d1b5_322
                            value_344 = _Cell(value_343)
                            _stmt_stack[-1].append(value_344)
                            value_345 = local_t2p_l15594_ca24dac2a1_325
                            value_346 = _Cell(value_345)
                            _stmt_stack[-1].append(value_346)
                            value_347 = local_t2p_l15596_41995d2de0_341
                            value_348 = _Cell(value_347)
                            _stmt_stack[-1].append(value_348)
                            value_349 = _Cell(True)
                            _stmt_stack[-1].append(value_349)
                            value_350 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_344, value_346, value_348, value_349)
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
                        value_351 = local_t2p_l15596_41995d2de0_341
                        value_352 = value_351
                    value_353 = _roots.keep(value_352)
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
                    try:
                        value_354 = local_t2p_l15569_ce809cf119_17.get()
                        local_t2p_l15597_ccd4133658_354 = value_354
                        _roots.scopes[-1].append(local_t2p_l15597_ccd4133658_354)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_356 = "packageRealms"
                        value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_356,))
                        local_t2p_l15598_7994555ed6_357 = value_357
                        _roots.scopes[-1].append(local_t2p_l15598_7994555ed6_357)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_359 = local_t2p_l15556_06ccc25cc8_4.get()
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = _Cell(value_361)
                            _stmt_stack[-1].append(value_362)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_363 = local_t2p_l15569_ce809cf119_17.get()
                                    _stmt_stack[-1].append(value_363)
                                    value_364 = _Cell(value_363)
                                    _stmt_stack[-1].append(value_364)
                                    value_365 = _Cell("mainRealm")
                                    _stmt_stack[-1].append(value_365)
                                    value_366 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_364, value_365)
                                    _stmt_stack[-1].append(value_366)
                                    value_367 = _Cell(value_366)
                                    _stmt_stack[-1].append(value_367)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_368 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_368)
                                            local_t2p_l15599_a60ed5008c_368 = value_368
                                            _roots.scopes[-1].append(local_t2p_l15599_a60ed5008c_368)
                                        with _roots.heap.statement_context:
                                            value_370 = local_t2p_l15599_a60ed5008c_368
                                            value_371 = _Cell(value_370)
                                            _stmt_stack[-1].append(value_371)
                                            value_372 = _Cell("__ModuleLoader__")
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = local_t2p_l15570_4c799580cf_18.get()
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = _Cell(value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = _Cell("registrationTarget")
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_374, value_375)
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = _Cell(value_376)
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_371, value_372, value_377)
                                        value_379 = local_t2p_l15599_a60ed5008c_368
                                        value_380 = value_379
                                    value_381 = _Cell(value_380)
                                    _stmt_stack[-1].append(value_381)
                                    value_382 = _roots.keep(_Vector([value_367, value_381], 2))
                                    local_t2p_l15600_7bf15c3a4f_382 = _roots.bind(_Cell(value_382))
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
                                value_384 = _roots.keep(local_t2p_l15600_7bf15c3a4f_382)
                                value_385 = value_384
                            value_386 = _Cell(value_385)
                            _stmt_stack[-1].append(value_386)
                            value_387 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_362, value_386)
                            _stmt_stack[-1].append(value_387)
                            local_t2p_l15601_bfed806993_387 = value_387
                            _roots.scopes[-1].append(local_t2p_l15601_bfed806993_387)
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
                            value_389 = local_t2p_l15597_ccd4133658_354
                            value_390 = _Cell(value_389)
                            _stmt_stack[-1].append(value_390)
                            value_391 = local_t2p_l15598_7994555ed6_357
                            value_392 = _Cell(value_391)
                            _stmt_stack[-1].append(value_392)
                            value_393 = local_t2p_l15601_bfed806993_387
                            value_394 = _Cell(value_393)
                            _stmt_stack[-1].append(value_394)
                            value_395 = _Cell(True)
                            _stmt_stack[-1].append(value_395)
                            value_396 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_390, value_392, value_394, value_395)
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
                        value_397 = local_t2p_l15601_bfed806993_387
                        value_398 = value_397
                    value_399 = _roots.keep(value_398)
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
                    try:
                        value_400 = local_t2p_l15569_ce809cf119_17.get()
                        local_t2p_l15602_a74dd2e01d_400 = value_400
                        _roots.scopes[-1].append(local_t2p_l15602_a74dd2e01d_400)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_402 = "installRealmRegistry"
                        value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
                        local_t2p_l15603_b0df1bfcec_403 = value_403
                        _roots.scopes[-1].append(local_t2p_l15603_b0df1bfcec_403)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_405 = local_t2p_l15569_ce809cf119_17.get()
                            _stmt_stack[-1].append(value_405)
                            value_406 = _Cell(value_405)
                            _stmt_stack[-1].append(value_406)
                            value_407 = _Cell("packageRealms")
                            _stmt_stack[-1].append(value_407)
                            value_408 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_406, value_407)
                            _stmt_stack[-1].append(value_408)
                            value_409 = _Cell(value_408)
                            _stmt_stack[-1].append(value_409)
                            value_410 = _Cell("installRealmRegistry")
                            _stmt_stack[-1].append(value_410)
                            value_411 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_409, value_410)
                            _stmt_stack[-1].append(value_411)
                            local_t2p_l15604_f39c082219_411 = value_411
                            _roots.scopes[-1].append(local_t2p_l15604_f39c082219_411)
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
                            value_413 = local_t2p_l15602_a74dd2e01d_400
                            value_414 = _Cell(value_413)
                            _stmt_stack[-1].append(value_414)
                            value_415 = local_t2p_l15603_b0df1bfcec_403
                            value_416 = _Cell(value_415)
                            _stmt_stack[-1].append(value_416)
                            value_417 = local_t2p_l15604_f39c082219_411
                            value_418 = _Cell(value_417)
                            _stmt_stack[-1].append(value_418)
                            value_419 = _Cell(True)
                            _stmt_stack[-1].append(value_419)
                            value_420 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_414, value_416, value_418, value_419)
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
                        value_421 = local_t2p_l15604_f39c082219_411
                        value_422 = value_421
                    value_423 = _roots.keep(value_422)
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
                    try:
                        value_424 = local_t2p_l15569_ce809cf119_17.get()
                        local_t2p_l15605_0187908e4c_424 = value_424
                        _roots.scopes[-1].append(local_t2p_l15605_0187908e4c_424)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_426 = "entries"
                        value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_426,))
                        local_t2p_l15606_641800300c_427 = value_427
                        _roots.scopes[-1].append(local_t2p_l15606_641800300c_427)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_429 = local_t2p_l15558_dbf4cc4908_6.get()
                            _stmt_stack[-1].append(value_429)
                            value_430 = _Cell(value_429)
                            _stmt_stack[-1].append(value_430)
                            value_431 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_430)
                            _stmt_stack[-1].append(value_431)
                            value_432 = _Cell(value_431)
                            _stmt_stack[-1].append(value_432)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_433 = local_t2p_l15569_ce809cf119_17.get()
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = _Cell(value_433)
                                    _stmt_stack[-1].append(value_434)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_435 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_435)
                                            local_t2p_l15607_6f6f365b57_435 = value_435
                                            _roots.scopes[-1].append(local_t2p_l15607_6f6f365b57_435)
                                        with _roots.heap.statement_context:
                                            value_437 = local_t2p_l15607_6f6f365b57_435
                                            value_438 = _Cell(value_437)
                                            _stmt_stack[-1].append(value_438)
                                            value_439 = _Cell("update")
                                            _stmt_stack[-1].append(value_439)
                                            value_440 = _Cell("update")
                                            _stmt_stack[-1].append(value_440)
                                            value_441 = _Cell(2.0)
                                            _stmt_stack[-1].append(value_441)
                                            value_442 = _Cell("(manifest,managed)=>{this.updateManifest(manifest,managed)}")
                                            _stmt_stack[-1].append(value_442)
                                            value_443 = _Cell(False)
                                            _stmt_stack[-1].append(value_443)
                                            value_444 = _Cell(True)
                                            _stmt_stack[-1].append(value_444)
                                            value_445 = local_t2p_l15552_97cb0d4bdc_0.get()
                                            _stmt_stack[-1].append(value_445)
                                            value_446 = _Cell(value_445)
                                            _stmt_stack[-1].append(value_446)
                                            value_447 = local_t2p_l15569_ce809cf119_17.get()
                                            _stmt_stack[-1].append(value_447)
                                            value_448 = _Cell(value_447)
                                            _stmt_stack[-1].append(value_448)
                                            def value_449(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_call_23683____1cebd3452f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_450 = capture0.get()
                                                    value_451 = _Cell(value_450)
                                                    value_452 = capture1.get()
                                                    value_453 = _storage._copy_e18b50ad06c684(value_452, True)
                                                    value_454 = _Cell(value_453)
                                                    return value_449(value_451, value_454)
                                                return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_call_23683____1cebd3452f, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_call_23683____1cebd3452f), (state, capture0, capture1,))
                                            value_455 = _roots.keep(value_449(value_446, value_448))
                                            value_456 = _Cell(value_455)
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_440, value_441, value_442, value_443, value_444, value_456)
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = _Cell(value_457)
                                            _stmt_stack[-1].append(value_458)
                                            value_459 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_438, value_439, value_458)
                                        with _roots.heap.statement_context:
                                            value_460 = local_t2p_l15607_6f6f365b57_435
                                            value_461 = _Cell(value_460)
                                            _stmt_stack[-1].append(value_461)
                                            value_462 = _Cell("invalidateForReplacement")
                                            _stmt_stack[-1].append(value_462)
                                            value_463 = _Cell("invalidateForReplacement")
                                            _stmt_stack[-1].append(value_463)
                                            value_464 = _Cell(2.0)
                                            _stmt_stack[-1].append(value_464)
                                            value_465 = _Cell("(id,rev)=>{if(this.bootstrapIds.has(id))throw new Error(`client-modules: replacing bootstrap module ${id} requires a page reload`);this.drop(id,rev,true)}")
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = _Cell(False)
                                            _stmt_stack[-1].append(value_466)
                                            value_467 = _Cell(True)
                                            _stmt_stack[-1].append(value_467)
                                            value_468 = local_t2p_l15552_97cb0d4bdc_0.get()
                                            _stmt_stack[-1].append(value_468)
                                            value_469 = _Cell(value_468)
                                            _stmt_stack[-1].append(value_469)
                                            value_470 = local_t2p_l15569_ce809cf119_17.get()
                                            _stmt_stack[-1].append(value_470)
                                            value_471 = _Cell(value_470)
                                            _stmt_stack[-1].append(value_471)
                                            def value_472(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_23768____4b3c393b19(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_473 = capture0.get()
                                                    value_474 = _Cell(value_473)
                                                    value_475 = capture1.get()
                                                    value_476 = _storage._copy_e18b50ad06c684(value_475, True)
                                                    value_477 = _Cell(value_476)
                                                    return value_472(value_474, value_477)
                                                return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_23768____4b3c393b19, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_call_23768____4b3c393b19), (state, capture0, capture1,))
                                            value_478 = _roots.keep(value_472(value_469, value_471))
                                            value_479 = _Cell(value_478)
                                            _stmt_stack[-1].append(value_479)
                                            value_480 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_463, value_464, value_465, value_466, value_467, value_479)
                                            _stmt_stack[-1].append(value_480)
                                            value_481 = _Cell(value_480)
                                            _stmt_stack[-1].append(value_481)
                                            value_482 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_461, value_462, value_481)
                                        with _roots.heap.statement_context:
                                            value_483 = local_t2p_l15607_6f6f365b57_435
                                            value_484 = _Cell(value_483)
                                            _stmt_stack[-1].append(value_484)
                                            value_485 = _Cell("releaseReplaced")
                                            _stmt_stack[-1].append(value_485)
                                            value_486 = _Cell("releaseReplaced")
                                            _stmt_stack[-1].append(value_486)
                                            value_487 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_487)
                                            value_488 = _Cell("id=>{if(this.replaced.delete(this.resolveModuleId(id)))this.publishModules()}")
                                            _stmt_stack[-1].append(value_488)
                                            value_489 = _Cell(False)
                                            _stmt_stack[-1].append(value_489)
                                            value_490 = _Cell(True)
                                            _stmt_stack[-1].append(value_490)
                                            value_491 = local_t2p_l15552_97cb0d4bdc_0.get()
                                            _stmt_stack[-1].append(value_491)
                                            value_492 = _Cell(value_491)
                                            _stmt_stack[-1].append(value_492)
                                            value_493 = local_t2p_l15569_ce809cf119_17.get()
                                            _stmt_stack[-1].append(value_493)
                                            value_494 = _Cell(value_493)
                                            _stmt_stack[-1].append(value_494)
                                            def value_495(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_call_23939____43806d431f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_496 = capture0.get()
                                                    value_497 = _Cell(value_496)
                                                    value_498 = capture1.get()
                                                    value_499 = _storage._copy_e18b50ad06c684(value_498, True)
                                                    value_500 = _Cell(value_499)
                                                    return value_495(value_497, value_500)
                                                return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_call_23939____43806d431f, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_call_23939____43806d431f), (state, capture0, capture1,))
                                            value_501 = _roots.keep(value_495(value_492, value_494))
                                            value_502 = _Cell(value_501)
                                            _stmt_stack[-1].append(value_502)
                                            value_503 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_486, value_487, value_488, value_489, value_490, value_502)
                                            _stmt_stack[-1].append(value_503)
                                            value_504 = _Cell(value_503)
                                            _stmt_stack[-1].append(value_504)
                                            value_505 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_484, value_485, value_504)
                                        with _roots.heap.statement_context:
                                            value_506 = local_t2p_l15607_6f6f365b57_435
                                            value_507 = _Cell(value_506)
                                            _stmt_stack[-1].append(value_507)
                                            value_508 = _Cell("prune")
                                            _stmt_stack[-1].append(value_508)
                                            value_509 = _Cell("prune")
                                            _stmt_stack[-1].append(value_509)
                                            value_510 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_510)
                                            value_511 = _Cell("roots=>{this.prune(roots)}")
                                            _stmt_stack[-1].append(value_511)
                                            value_512 = _Cell(False)
                                            _stmt_stack[-1].append(value_512)
                                            value_513 = _Cell(True)
                                            _stmt_stack[-1].append(value_513)
                                            value_514 = local_t2p_l15552_97cb0d4bdc_0.get()
                                            _stmt_stack[-1].append(value_514)
                                            value_515 = _Cell(value_514)
                                            _stmt_stack[-1].append(value_515)
                                            value_516 = local_t2p_l15569_ce809cf119_17.get()
                                            _stmt_stack[-1].append(value_516)
                                            value_517 = _Cell(value_516)
                                            _stmt_stack[-1].append(value_517)
                                            def value_518(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_24023____e0f5539b52(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_519 = capture0.get()
                                                    value_520 = _Cell(value_519)
                                                    value_521 = capture1.get()
                                                    value_522 = _storage._copy_e18b50ad06c684(value_521, True)
                                                    value_523 = _Cell(value_522)
                                                    return value_518(value_520, value_523)
                                                return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_24023____e0f5539b52, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_call_24023____e0f5539b52), (state, capture0, capture1,))
                                            value_524 = _roots.keep(value_518(value_515, value_517))
                                            value_525 = _Cell(value_524)
                                            _stmt_stack[-1].append(value_525)
                                            value_526 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_509, value_510, value_511, value_512, value_513, value_525)
                                            _stmt_stack[-1].append(value_526)
                                            value_527 = _Cell(value_526)
                                            _stmt_stack[-1].append(value_527)
                                            value_528 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_507, value_508, value_527)
                                        value_529 = local_t2p_l15607_6f6f365b57_435
                                        value_530 = value_529
                                    value_531 = _Cell(value_530)
                                    _stmt_stack[-1].append(value_531)
                                    value_532 = _roots.keep(_Vector([value_434, value_531], 2))
                                    local_t2p_l15608_5378c22662_532 = _roots.bind(_Cell(value_532))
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
                                value_534 = _roots.keep(local_t2p_l15608_5378c22662_532)
                                value_535 = value_534
                            value_536 = _Cell(value_535)
                            _stmt_stack[-1].append(value_536)
                            value_537 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_432, value_536)
                            _stmt_stack[-1].append(value_537)
                            local_t2p_l15609_4a2f0a5260_537 = value_537
                            _roots.scopes[-1].append(local_t2p_l15609_4a2f0a5260_537)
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
                            value_539 = local_t2p_l15605_0187908e4c_424
                            value_540 = _Cell(value_539)
                            _stmt_stack[-1].append(value_540)
                            value_541 = local_t2p_l15606_641800300c_427
                            value_542 = _Cell(value_541)
                            _stmt_stack[-1].append(value_542)
                            value_543 = local_t2p_l15609_4a2f0a5260_537
                            value_544 = _Cell(value_543)
                            _stmt_stack[-1].append(value_544)
                            value_545 = _Cell(True)
                            _stmt_stack[-1].append(value_545)
                            value_546 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_540, value_542, value_544, value_545)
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
                        value_547 = local_t2p_l15609_4a2f0a5260_537
                        value_548 = value_547
                    value_549 = _roots.keep(value_548)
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
                    try:
                        value_550 = local_t2p_l15569_ce809cf119_17.get()
                        local_t2p_l15610_2767ac0d69_550 = value_550
                        _roots.scopes[-1].append(local_t2p_l15610_2767ac0d69_550)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_552 = "resolveAsset"
                        value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_552,))
                        local_t2p_l15611_0f24710f82_553 = value_553
                        _roots.scopes[-1].append(local_t2p_l15611_0f24710f82_553)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_555 = local_t2p_l15570_4c799580cf_18.get()
                                    _stmt_stack[-1].append(value_555)
                                    value_556 = _Cell(value_555)
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = _Cell("resolveAsset")
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_556, value_557)
                                    _stmt_stack[-1].append(value_558)
                                    local_t2p_l15612_56c601896a_558 = value_558
                                    _roots.scopes[-1].append(local_t2p_l15612_56c601896a_558)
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
                                value_560 = local_t2p_l15612_56c601896a_558
                                value_561 = value_560.tag
                                value_562 = value_561 == 0
                                value_563 = value_562
                                if not value_562:
                                    value_564 = local_t2p_l15612_56c601896a_558
                                    value_565 = value_564.tag
                                    value_566 = value_565 == 1
                                    value_563 = value_566
                                if value_563:
                                    value_568 = _Cell("")
                                    _stmt_stack[-1].append(value_568)
                                    value_569 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_569)
                                    value_570 = _Cell("reference=>reference")
                                    _stmt_stack[-1].append(value_570)
                                    value_571 = _Cell(False)
                                    _stmt_stack[-1].append(value_571)
                                    value_572 = _Cell(True)
                                    _stmt_stack[-1].append(value_572)
                                    value_573 = local_t2p_l15552_97cb0d4bdc_0.get()
                                    _stmt_stack[-1].append(value_573)
                                    value_574 = _Cell(value_573)
                                    _stmt_stack[-1].append(value_574)
                                    def value_575(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_24093____5819693496(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_576 = capture0.get()
                                            value_577 = _Cell(value_576)
                                            return value_575(value_577)
                                        return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_24093____5819693496, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_call_24093____5819693496), (state, capture0,))
                                    value_578 = _roots.keep(value_575(value_574))
                                    value_579 = _Cell(value_578)
                                    _stmt_stack[-1].append(value_579)
                                    value_580 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_568, value_569, value_570, value_571, value_572, value_579)
                                    _stmt_stack[-1].append(value_580)
                                    value_567 = value_580
                                else:
                                    value_581 = local_t2p_l15612_56c601896a_558
                                    value_567 = value_581
                                value_582 = _roots.keep(value_567)
                            local_t2p_l15613_20c7f7c052_582 = value_582
                            _roots.scopes[-1].append(local_t2p_l15613_20c7f7c052_582)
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
                            value_584 = local_t2p_l15610_2767ac0d69_550
                            value_585 = _Cell(value_584)
                            _stmt_stack[-1].append(value_585)
                            value_586 = local_t2p_l15611_0f24710f82_553
                            value_587 = _Cell(value_586)
                            _stmt_stack[-1].append(value_587)
                            value_588 = local_t2p_l15613_20c7f7c052_582
                            value_589 = _Cell(value_588)
                            _stmt_stack[-1].append(value_589)
                            value_590 = _Cell(True)
                            _stmt_stack[-1].append(value_590)
                            value_591 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_585, value_587, value_589, value_590)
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
                        value_592 = local_t2p_l15613_20c7f7c052_582
                        value_593 = value_592
                    value_594 = _roots.keep(value_593)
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_595 = local_t2p_l15570_4c799580cf_18.get()
                        _stmt_stack[-1].append(value_595)
                        value_596 = _Cell(value_595)
                        _stmt_stack[-1].append(value_596)
                        value_597 = _Cell("manifest")
                        _stmt_stack[-1].append(value_597)
                        value_598 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_596, value_597)
                        _stmt_stack[-1].append(value_598)
                        value_599 = _Cell(value_598)
                        _stmt_stack[-1].append(value_599)
                        value_600 = _Cell("modules")
                        _stmt_stack[-1].append(value_600)
                        value_601 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_599, value_600)
                        _stmt_stack[-1].append(value_601)
                        value_602 = _Cell(value_601)
                        _stmt_stack[-1].append(value_602)
                        value_603 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_602)
                        _stmt_stack[-1].append(value_603)
                        local_t2p_l15614_dcb6bc7f2c_603 = _roots.bind(_Cell(value_603))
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
                        value_605 = local_t2p_l15614_dcb6bc7f2c_603.get()
                        _stmt_stack[-1].append(value_605)
                        value_606 = _Cell(value_605)
                        _stmt_stack[-1].append(value_606)
                        value_607 = _Cell(0.0)
                        _stmt_stack[-1].append(value_607)
                        value_608 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_606, value_607)
                        local_t2p_l15615_4acf702cb5_608 = value_608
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
                    with _roots.heap.statement_context:
                        value_610 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_612 = local_t2p_l15615_4acf702cb5_608
                                            value_613 = value_612 >= 0.0
                                            value_614 = value_613
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_614:
                                            break
                                        try:
                                            def value_615():
                                                nonlocal local_t2p_l15615_4acf702cb5_608
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_616 = local_t2p_l15614_dcb6bc7f2c_603.get()
                                                        _stmt_stack[-1].append(value_616)
                                                        value_617 = _Cell(value_616)
                                                        _stmt_stack[-1].append(value_617)
                                                        value_618 = local_t2p_l15615_4acf702cb5_608
                                                        value_619 = _Cell(value_618)
                                                        _stmt_stack[-1].append(value_619)
                                                        value_620 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_617, value_619)
                                                        _stmt_stack[-1].append(value_620)
                                                        local_t2p_l15616_dee45968db_620 = value_620
                                                        _roots.scopes[-1].append(local_t2p_l15616_dee45968db_620)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_622 = local_t2p_l15569_ce809cf119_17.get()
                                                                _stmt_stack[-1].append(value_622)
                                                                value_623 = _Cell(value_622)
                                                                _stmt_stack[-1].append(value_623)
                                                                value_624 = _Cell("graphRows")
                                                                _stmt_stack[-1].append(value_624)
                                                                value_625 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_623, value_624)
                                                                _stmt_stack[-1].append(value_625)
                                                                local_t2p_l15617_763df4a035_625 = value_625
                                                                _roots.scopes[-1].append(local_t2p_l15617_763df4a035_625)
                                                            with _roots.heap.statement_context:
                                                                value_627 = local_t2p_l15617_763df4a035_625
                                                                value_628 = _Cell(value_627)
                                                                _stmt_stack[-1].append(value_628)
                                                                value_629 = "set"
                                                                value_630 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_629,))
                                                                _stmt_stack[-1].append(value_630)
                                                                value_631 = _Cell(value_630)
                                                                _stmt_stack[-1].append(value_631)
                                                                value_632 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_628, value_631)
                                                                _stmt_stack[-1].append(value_632)
                                                                local_t2p_l15618_73f1891d90_632 = value_632
                                                                _roots.scopes[-1].append(local_t2p_l15618_73f1891d90_632)
                                                            with _roots.heap.statement_context:
                                                                value_634 = local_t2p_l15617_763df4a035_625
                                                                value_635 = _Cell(value_634)
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = local_t2p_l15618_73f1891d90_632
                                                                value_637 = _Cell(value_636)
                                                                _stmt_stack[-1].append(value_637)
                                                                value_638 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_635, value_637)
                                                                _stmt_stack[-1].append(value_638)
                                                                local_t2p_l15619_f61bcbd36e_638 = value_638
                                                                _roots.scopes[-1].append(local_t2p_l15619_f61bcbd36e_638)
                                                            value_640 = local_t2p_l15619_f61bcbd36e_638
                                                            value_641 = _Cell(value_640)
                                                            _stmt_stack[-1].append(value_641)
                                                            value_642 = local_t2p_l15617_763df4a035_625
                                                            value_643 = _Cell(value_642)
                                                            _stmt_stack[-1].append(value_643)
                                                            value_644 = local_t2p_l15618_73f1891d90_632
                                                            value_645 = _Cell(value_644)
                                                            _stmt_stack[-1].append(value_645)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_646 = local_t2p_l15616_dee45968db_620
                                                                    value_647 = _Cell(value_646)
                                                                    _stmt_stack[-1].append(value_647)
                                                                    value_648 = _Cell("id")
                                                                    _stmt_stack[-1].append(value_648)
                                                                    value_649 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_647, value_648)
                                                                    _stmt_stack[-1].append(value_649)
                                                                    value_650 = _Cell(value_649)
                                                                    _stmt_stack[-1].append(value_650)
                                                                    value_651 = local_t2p_l15616_dee45968db_620
                                                                    value_652 = _Cell(value_651)
                                                                    _stmt_stack[-1].append(value_652)
                                                                    value_653 = _roots.keep(_Vector([value_650, value_652], 2))
                                                                    local_t2p_l15620_3e27981359_653 = _roots.bind(_Cell(value_653))
                                                                value_655 = _roots.keep(local_t2p_l15620_3e27981359_653)
                                                                value_656 = value_655
                                                            value_657 = _Cell(value_656)
                                                            _stmt_stack[-1].append(value_657)
                                                            value_658 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_641, value_643, value_645, value_657)
                                                            _stmt_stack[-1].append(value_658)
                                                            value_659 = value_658
                                            value_615()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_660():
                                                nonlocal local_t2p_l15615_4acf702cb5_608
                                                _stmt_stack.append([])
                                                try:
                                                    value_661 = local_t2p_l15614_dcb6bc7f2c_603.get()
                                                    _stmt_stack[-1].append(value_661)
                                                    value_662 = _Cell(value_661)
                                                    _stmt_stack[-1].append(value_662)
                                                    value_663 = local_t2p_l15615_4acf702cb5_608
                                                    value_664 = value_663 + 1.0
                                                    value_665 = _Cell(value_664)
                                                    _stmt_stack[-1].append(value_665)
                                                    value_666 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_662, value_665)
                                                    local_t2p_l15615_4acf702cb5_608 = value_666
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
                                            value_660()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_611:
                                if value_611.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l15621_370303da4e_666 = _roots.bind(_Cell(value_611.value))
                                        with _roots.heap.statement_context:
                                            value_668 = None
                                            try:
                                                try:
                                                    def value_670():
                                                        nonlocal local_t2p_l15615_4acf702cb5_608
                                                        with _roots.heap.statement_context:
                                                            value_671 = local_t2p_l15614_dcb6bc7f2c_603.get()
                                                            _stmt_stack[-1].append(value_671)
                                                            value_672 = _Cell(value_671)
                                                            _stmt_stack[-1].append(value_672)
                                                            value_673 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_672)
                                                    value_670()
                                                except _Thrown as value_669:
                                                    if value_669.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l15622_a181d90a8a_673 = _roots.bind(_Cell(value_669.value))
                                                    else:
                                                        raise
                                            except BaseException as value_669:
                                                value_668 = value_669
                                            if not isinstance(value_668, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_668):
                                                        pass
                                                except BaseException as value_669:
                                                    value_668 = value_669
                                            if value_668 is not None:
                                                raise value_668
                                        _stmt_stack.append([])
                                        try:
                                            value_675 = local_t2p_l15621_370303da4e_666.get()
                                            _stmt_stack[-1].append(value_675)
                                            raise _Thrown("_exception_e18b50ad06c684", value_675, True)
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
                                else:
                                    raise
                        except BaseException as value_611:
                            value_610 = value_611
                        if not isinstance(value_610, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_610):
                                    _stmt_stack.append([])
                                    try:
                                        value_676 = local_t2p_l15614_dcb6bc7f2c_603.get()
                                        _stmt_stack[-1].append(value_676)
                                        value_677 = _Cell(value_676)
                                        _stmt_stack[-1].append(value_677)
                                        value_678 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_677)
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
                            except BaseException as value_611:
                                value_610 = value_611
                        if value_610 is not None:
                            raise value_610
            _stmt_stack.append([])
            try:
                value_679 = local_t2p_l15587_46e673d9e3_291.get()
                _stmt_stack[-1].append(value_679)
                value_680 = _Cell(value_679)
                _stmt_stack[-1].append(value_680)
                value_681 = local_t2p_l15555_6ebc1d9d1e_3.get()
                _stmt_stack[-1].append(value_681)
                value_682 = _Cell(value_681)
                _stmt_stack[-1].append(value_682)
                value_683 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_682)
                _stmt_stack[-1].append(value_683)
                value_684 = _Cell(value_683)
                _stmt_stack[-1].append(value_684)
                value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_685)
                value_686 = _Cell(value_685)
                _stmt_stack[-1].append(value_686)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_687 = local_t2p_l15570_4c799580cf_18.get()
                        _stmt_stack[-1].append(value_687)
                        value_688 = _Cell(value_687)
                        _stmt_stack[-1].append(value_688)
                        value_689 = _Cell("bootstrapModule")
                        _stmt_stack[-1].append(value_689)
                        value_690 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_688, value_689)
                        _stmt_stack[-1].append(value_690)
                        value_691 = _Cell(value_690)
                        _stmt_stack[-1].append(value_691)
                        value_692 = _Cell("id")
                        _stmt_stack[-1].append(value_692)
                        value_693 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_691, value_692)
                        _stmt_stack[-1].append(value_693)
                        value_694 = _Cell(value_693)
                        _stmt_stack[-1].append(value_694)
                        value_695 = _roots.keep(_Vector([value_694], 1))
                        local_t2p_l15623_d14def99f7_695 = _roots.bind(_Cell(value_695))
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
                    value_697 = _roots.keep(local_t2p_l15623_d14def99f7_695)
                    value_698 = value_697
                value_699 = _Cell(value_698)
                _stmt_stack[-1].append(value_699)
                value_700 = _Cell("stripClientSuffix")
                _stmt_stack[-1].append(value_700)
                value_701 = _Cell(True)
                _stmt_stack[-1].append(value_701)
                value_702 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_684, value_686, value_699, value_700, value_701)
                _stmt_stack[-1].append(value_702)
                value_703 = _Cell(value_702)
                _stmt_stack[-1].append(value_703)
                value_704 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_680, value_703)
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
                        value_705 = local_t2p_l15569_ce809cf119_17.get()
                        _stmt_stack[-1].append(value_705)
                        value_706 = _Cell(value_705)
                        _stmt_stack[-1].append(value_706)
                        value_707 = _Cell("bootstrapIds")
                        _stmt_stack[-1].append(value_707)
                        value_708 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_706, value_707)
                        _stmt_stack[-1].append(value_708)
                        local_t2p_l15624_d41cc0d189_708 = value_708
                        _roots.scopes[-1].append(local_t2p_l15624_d41cc0d189_708)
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
                        value_710 = local_t2p_l15624_d41cc0d189_708
                        value_711 = _Cell(value_710)
                        _stmt_stack[-1].append(value_711)
                        value_712 = "add"
                        value_713 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_712,))
                        _stmt_stack[-1].append(value_713)
                        value_714 = _Cell(value_713)
                        _stmt_stack[-1].append(value_714)
                        value_715 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_711, value_714)
                        _stmt_stack[-1].append(value_715)
                        local_t2p_l15625_ed17daf617_715 = value_715
                        _roots.scopes[-1].append(local_t2p_l15625_ed17daf617_715)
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
                        value_717 = local_t2p_l15624_d41cc0d189_708
                        value_718 = _Cell(value_717)
                        _stmt_stack[-1].append(value_718)
                        value_719 = local_t2p_l15625_ed17daf617_715
                        value_720 = _Cell(value_719)
                        _stmt_stack[-1].append(value_720)
                        value_721 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_718, value_720)
                        _stmt_stack[-1].append(value_721)
                        local_t2p_l15626_281a939d98_721 = value_721
                        _roots.scopes[-1].append(local_t2p_l15626_281a939d98_721)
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
                    value_723 = local_t2p_l15626_281a939d98_721
                    value_724 = _Cell(value_723)
                    _stmt_stack[-1].append(value_724)
                    value_725 = local_t2p_l15624_d41cc0d189_708
                    value_726 = _Cell(value_725)
                    _stmt_stack[-1].append(value_726)
                    value_727 = local_t2p_l15625_ed17daf617_715
                    value_728 = _Cell(value_727)
                    _stmt_stack[-1].append(value_728)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_729 = local_t2p_l15587_46e673d9e3_291.get()
                            _stmt_stack[-1].append(value_729)
                            value_730 = _Cell(value_729)
                            _stmt_stack[-1].append(value_730)
                            value_731 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_730)
                            _stmt_stack[-1].append(value_731)
                            value_732 = _Cell(value_731)
                            _stmt_stack[-1].append(value_732)
                            value_733 = _roots.keep(_Vector([value_732], 1))
                            local_t2p_l15627_89cd7ff2fd_733 = _roots.bind(_Cell(value_733))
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
                        value_735 = _roots.keep(local_t2p_l15627_89cd7ff2fd_733)
                        value_736 = value_735
                    value_737 = _Cell(value_736)
                    _stmt_stack[-1].append(value_737)
                    value_738 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_724, value_726, value_728, value_737)
                    _stmt_stack[-1].append(value_738)
                    value_739 = value_738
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
                        value_740 = local_t2p_l15569_ce809cf119_17.get()
                        _stmt_stack[-1].append(value_740)
                        value_741 = _Cell(value_740)
                        _stmt_stack[-1].append(value_741)
                        value_742 = _Cell("loadCache")
                        _stmt_stack[-1].append(value_742)
                        value_743 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_741, value_742)
                        _stmt_stack[-1].append(value_743)
                        local_t2p_l15628_ea84051256_743 = value_743
                        _roots.scopes[-1].append(local_t2p_l15628_ea84051256_743)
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
                        value_745 = local_t2p_l15628_ea84051256_743
                        value_746 = _Cell(value_745)
                        _stmt_stack[-1].append(value_746)
                        value_747 = "set"
                        value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_747,))
                        _stmt_stack[-1].append(value_748)
                        value_749 = _Cell(value_748)
                        _stmt_stack[-1].append(value_749)
                        value_750 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_746, value_749)
                        _stmt_stack[-1].append(value_750)
                        local_t2p_l15629_aa7bef1715_750 = value_750
                        _roots.scopes[-1].append(local_t2p_l15629_aa7bef1715_750)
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
                        value_752 = local_t2p_l15628_ea84051256_743
                        value_753 = _Cell(value_752)
                        _stmt_stack[-1].append(value_753)
                        value_754 = local_t2p_l15629_aa7bef1715_750
                        value_755 = _Cell(value_754)
                        _stmt_stack[-1].append(value_755)
                        value_756 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_753, value_755)
                        _stmt_stack[-1].append(value_756)
                        local_t2p_l15630_c2f4d62761_756 = value_756
                        _roots.scopes[-1].append(local_t2p_l15630_c2f4d62761_756)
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
                    value_758 = local_t2p_l15630_c2f4d62761_756
                    value_759 = _Cell(value_758)
                    _stmt_stack[-1].append(value_759)
                    value_760 = local_t2p_l15628_ea84051256_743
                    value_761 = _Cell(value_760)
                    _stmt_stack[-1].append(value_761)
                    value_762 = local_t2p_l15629_aa7bef1715_750
                    value_763 = _Cell(value_762)
                    _stmt_stack[-1].append(value_763)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_764 = local_t2p_l15587_46e673d9e3_291.get()
                            _stmt_stack[-1].append(value_764)
                            value_765 = _Cell(value_764)
                            _stmt_stack[-1].append(value_765)
                            value_766 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_765)
                            _stmt_stack[-1].append(value_766)
                            value_767 = _Cell(value_766)
                            _stmt_stack[-1].append(value_767)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_768 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_768)
                                    local_t2p_l15631_9e0af5449d_768 = value_768
                                    _roots.scopes[-1].append(local_t2p_l15631_9e0af5449d_768)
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
                                    value_770 = local_t2p_l15631_9e0af5449d_768
                                    value_771 = _Cell(value_770)
                                    _stmt_stack[-1].append(value_771)
                                    value_772 = _Cell("id")
                                    _stmt_stack[-1].append(value_772)
                                    value_773 = local_t2p_l15587_46e673d9e3_291.get()
                                    _stmt_stack[-1].append(value_773)
                                    value_774 = _Cell(value_773)
                                    _stmt_stack[-1].append(value_774)
                                    value_775 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_774)
                                    _stmt_stack[-1].append(value_775)
                                    value_776 = _Cell(value_775)
                                    _stmt_stack[-1].append(value_776)
                                    value_777 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_771, value_772, value_776)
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
                                    value_778 = local_t2p_l15631_9e0af5449d_768
                                    value_779 = _Cell(value_778)
                                    _stmt_stack[-1].append(value_779)
                                    value_780 = _Cell("ownerId")
                                    _stmt_stack[-1].append(value_780)
                                    value_781 = local_t2p_l15587_46e673d9e3_291.get()
                                    _stmt_stack[-1].append(value_781)
                                    value_782 = _Cell(value_781)
                                    _stmt_stack[-1].append(value_782)
                                    value_783 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_782)
                                    _stmt_stack[-1].append(value_783)
                                    value_784 = _Cell(value_783)
                                    _stmt_stack[-1].append(value_784)
                                    value_785 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_779, value_780, value_784)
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
                                    value_786 = local_t2p_l15631_9e0af5449d_768
                                    value_787 = _Cell(value_786)
                                    _stmt_stack[-1].append(value_787)
                                    value_788 = _Cell("isolation")
                                    _stmt_stack[-1].append(value_788)
                                    value_789 = local_t2p_l15554_75180effb5_2.get()
                                    _stmt_stack[-1].append(value_789)
                                    value_790 = _Cell(value_789)
                                    _stmt_stack[-1].append(value_790)
                                    value_791 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_790)
                                    _stmt_stack[-1].append(value_791)
                                    value_792 = _Cell(value_791)
                                    _stmt_stack[-1].append(value_792)
                                    value_793 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_787, value_788, value_792)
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
                                    value_794 = local_t2p_l15631_9e0af5449d_768
                                    value_795 = _Cell(value_794)
                                    _stmt_stack[-1].append(value_795)
                                    value_796 = _Cell("exports")
                                    _stmt_stack[-1].append(value_796)
                                    value_797 = local_t2p_l15570_4c799580cf_18.get()
                                    _stmt_stack[-1].append(value_797)
                                    value_798 = _Cell(value_797)
                                    _stmt_stack[-1].append(value_798)
                                    value_799 = _Cell("bootstrapModule")
                                    _stmt_stack[-1].append(value_799)
                                    value_800 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_798, value_799)
                                    _stmt_stack[-1].append(value_800)
                                    value_801 = _Cell(value_800)
                                    _stmt_stack[-1].append(value_801)
                                    value_802 = _Cell("exports")
                                    _stmt_stack[-1].append(value_802)
                                    value_803 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_801, value_802)
                                    _stmt_stack[-1].append(value_803)
                                    value_804 = _Cell(value_803)
                                    _stmt_stack[-1].append(value_804)
                                    value_805 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_795, value_796, value_804)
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
                                    value_806 = local_t2p_l15631_9e0af5449d_768
                                    value_807 = _Cell(value_806)
                                    _stmt_stack[-1].append(value_807)
                                    value_808 = _Cell("edges")
                                    _stmt_stack[-1].append(value_808)
                                    value_809 = _Cell("Set")
                                    _stmt_stack[-1].append(value_809)
                                    value_810 = _Cell(True)
                                    _stmt_stack[-1].append(value_810)
                                    value_811 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_809, value_810)
                                    _stmt_stack[-1].append(value_811)
                                    value_812 = _Cell(value_811)
                                    _stmt_stack[-1].append(value_812)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_813 = _Vector([], 0)
                                            local_t2p_l15632_2660984869_813 = _roots.bind(_Cell(value_813))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_815 = _roots.keep(local_t2p_l15632_2660984869_813)
                                        value_816 = value_815
                                    value_817 = _Cell(value_816)
                                    _stmt_stack[-1].append(value_817)
                                    value_818 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_812, value_817)
                                    _stmt_stack[-1].append(value_818)
                                    value_819 = _Cell(value_818)
                                    _stmt_stack[-1].append(value_819)
                                    value_820 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_807, value_808, value_819)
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
                                value_821 = local_t2p_l15631_9e0af5449d_768
                                value_822 = value_821
                            value_823 = _Cell(value_822)
                            _stmt_stack[-1].append(value_823)
                            value_824 = _roots.keep(_Vector([value_767, value_823], 2))
                            local_t2p_l15633_23ced3c895_824 = _roots.bind(_Cell(value_824))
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
                        value_826 = _roots.keep(local_t2p_l15633_23ced3c895_824)
                        value_827 = value_826
                    value_828 = _Cell(value_827)
                    _stmt_stack[-1].append(value_828)
                    value_829 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_759, value_761, value_763, value_828)
                    _stmt_stack[-1].append(value_829)
                    value_830 = value_829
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
                value_831 = local_t2p_l15588_25cb01dca4_295.get()
                _stmt_stack[-1].append(value_831)
                value_832 = _Cell(value_831)
                _stmt_stack[-1].append(value_832)
                value_833 = local_t2p_l15570_4c799580cf_18.get()
                _stmt_stack[-1].append(value_833)
                value_834 = _Cell(value_833)
                _stmt_stack[-1].append(value_834)
                value_835 = _Cell("registrationTarget")
                _stmt_stack[-1].append(value_835)
                value_836 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_834, value_835)
                _stmt_stack[-1].append(value_836)
                value_837 = _Cell(value_836)
                _stmt_stack[-1].append(value_837)
                value_838 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_832, value_837)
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
                value_839 = local_t2p_l15588_25cb01dca4_295.get()
                _stmt_stack[-1].append(value_839)
                value_840 = _Cell(value_839)
                _stmt_stack[-1].append(value_840)
                value_841 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_840)
                _stmt_stack[-1].append(value_841)
                value_842 = _Cell(value_841)
                _stmt_stack[-1].append(value_842)
                value_843 = _Cell("mode")
                _stmt_stack[-1].append(value_843)
                value_844 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_842, value_843)
                _stmt_stack[-1].append(value_844)
                value_845 = _Cell(value_844)
                _stmt_stack[-1].append(value_845)
                value_846 = "queue"
                value_847 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_846,))
                _stmt_stack[-1].append(value_847)
                value_848 = _Cell(value_847)
                _stmt_stack[-1].append(value_848)
                value_849 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_845, value_848)
                value_850 = not (value_849)
                value_851 = value_850
                value_852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_851,))
                _stmt_stack[-1].append(value_852)
                value_853 = _Cell(value_852)
                _stmt_stack[-1].append(value_853)
                value_854 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_853)
                if value_854:
                    _stmt_stack.append([])
                    try:
                        value_855 = _Cell("Error")
                        _stmt_stack[-1].append(value_855)
                        value_856 = _Cell(True)
                        _stmt_stack[-1].append(value_856)
                        value_857 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_855, value_856)
                        _stmt_stack[-1].append(value_857)
                        value_858 = _Cell(value_857)
                        _stmt_stack[-1].append(value_858)
                        with _roots.heap.scope_context:
                            try:
                                value_859 = "client-modules: window.__ModuleLoader__.create called after module-system boot"
                                value_860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_859,))
                                value_861 = _Cell(value_860)
                                value_862 = _Vector([value_861], 1)
                                local_t2p_l15634_c71c3e1f12_862 = _roots.bind(_Cell(value_862))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_864 = _roots.keep(local_t2p_l15634_c71c3e1f12_862)
                            value_865 = value_864
                        value_866 = _Cell(value_865)
                        _stmt_stack[-1].append(value_866)
                        value_867 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_858, value_866)
                        _stmt_stack[-1].append(value_867)
                        raise _Thrown("_exception_e18b50ad06c684", value_867, True)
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
                else:
                    pass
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
                value_868 = local_t2p_l15589_86d1ef4321_299
                value_869 = _Cell(value_868)
                _stmt_stack[-1].append(value_869)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_870 = local_t2p_l15588_25cb01dca4_295.get()
                        _stmt_stack[-1].append(value_870)
                        value_871 = _Cell(value_870)
                        _stmt_stack[-1].append(value_871)
                        value_872 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_871)
                        _stmt_stack[-1].append(value_872)
                        value_873 = _Cell(value_872)
                        _stmt_stack[-1].append(value_873)
                        value_874 = _Cell("pendingQueue")
                        _stmt_stack[-1].append(value_874)
                        value_875 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_873, value_874)
                        _stmt_stack[-1].append(value_875)
                        local_t2p_l15635_552da52c8d_875 = value_875
                        _roots.scopes[-1].append(local_t2p_l15635_552da52c8d_875)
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
                        value_877 = local_t2p_l15635_552da52c8d_875
                        value_878 = _Cell(value_877)
                        _stmt_stack[-1].append(value_878)
                        value_879 = "splice"
                        value_880 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_879,))
                        _stmt_stack[-1].append(value_880)
                        value_881 = _Cell(value_880)
                        _stmt_stack[-1].append(value_881)
                        value_882 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_878, value_881)
                        _stmt_stack[-1].append(value_882)
                        local_t2p_l15636_7ab05a9ce8_882 = value_882
                        _roots.scopes[-1].append(local_t2p_l15636_7ab05a9ce8_882)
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
                        value_884 = local_t2p_l15635_552da52c8d_875
                        value_885 = _Cell(value_884)
                        _stmt_stack[-1].append(value_885)
                        value_886 = local_t2p_l15636_7ab05a9ce8_882
                        value_887 = _Cell(value_886)
                        _stmt_stack[-1].append(value_887)
                        value_888 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_885, value_887)
                        _stmt_stack[-1].append(value_888)
                        local_t2p_l15637_197c76adf1_888 = value_888
                        _roots.scopes[-1].append(local_t2p_l15637_197c76adf1_888)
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
                    value_890 = local_t2p_l15637_197c76adf1_888
                    value_891 = _Cell(value_890)
                    _stmt_stack[-1].append(value_891)
                    value_892 = local_t2p_l15635_552da52c8d_875
                    value_893 = _Cell(value_892)
                    _stmt_stack[-1].append(value_893)
                    value_894 = local_t2p_l15636_7ab05a9ce8_882
                    value_895 = _Cell(value_894)
                    _stmt_stack[-1].append(value_895)
                    with _roots.heap.scope_context:
                        try:
                            value_896 = 0.0
                            value_897 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_896,))
                            value_898 = _Cell(value_897)
                            value_899 = _Vector([value_898], 1)
                            local_t2p_l15638_59d532c3a3_899 = _roots.bind(_Cell(value_899))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_901 = _roots.keep(local_t2p_l15638_59d532c3a3_899)
                        value_902 = value_901
                    value_903 = _Cell(value_902)
                    _stmt_stack[-1].append(value_903)
                    value_904 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_891, value_893, value_895, value_903)
                    _stmt_stack[-1].append(value_904)
                    value_905 = value_904
                value_906 = _Cell(value_905)
                _stmt_stack[-1].append(value_906)
                value_907 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_869, value_906)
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
                        value_908 = local_t2p_l15588_25cb01dca4_295.get()
                        _stmt_stack[-1].append(value_908)
                        value_909 = _Cell(value_908)
                        _stmt_stack[-1].append(value_909)
                        value_910 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_909)
                        _stmt_stack[-1].append(value_910)
                        local_t2p_l15639_8ecda4faec_910 = value_910
                        _roots.scopes[-1].append(local_t2p_l15639_8ecda4faec_910)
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
                        value_912 = "mode"
                        value_913 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_912,))
                        local_t2p_l15640_d2dbf4b385_913 = value_913
                        _roots.scopes[-1].append(local_t2p_l15640_d2dbf4b385_913)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_915 = "live"
                            value_916 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_915,))
                            local_t2p_l15641_840cc00a71_916 = value_916
                            _roots.scopes[-1].append(local_t2p_l15641_840cc00a71_916)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_918 = local_t2p_l15639_8ecda4faec_910
                            value_919 = _Cell(value_918)
                            _stmt_stack[-1].append(value_919)
                            value_920 = local_t2p_l15640_d2dbf4b385_913
                            value_921 = _Cell(value_920)
                            _stmt_stack[-1].append(value_921)
                            value_922 = local_t2p_l15641_840cc00a71_916
                            value_923 = _Cell(value_922)
                            _stmt_stack[-1].append(value_923)
                            value_924 = _Cell(True)
                            _stmt_stack[-1].append(value_924)
                            value_925 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_919, value_921, value_923, value_924)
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
                        value_926 = local_t2p_l15641_840cc00a71_916
                        value_927 = value_926
                    value_928 = _roots.keep(value_927)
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
                        value_929 = local_t2p_l15588_25cb01dca4_295.get()
                        _stmt_stack[-1].append(value_929)
                        value_930 = _Cell(value_929)
                        _stmt_stack[-1].append(value_930)
                        value_931 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_930)
                        _stmt_stack[-1].append(value_931)
                        local_t2p_l15642_433503b4f2_931 = value_931
                        _roots.scopes[-1].append(local_t2p_l15642_433503b4f2_931)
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
                        value_933 = "load"
                        value_934 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_933,))
                        local_t2p_l15643_f715c0d0b2_934 = value_934
                        _roots.scopes[-1].append(local_t2p_l15643_f715c0d0b2_934)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_936 = _Cell("")
                            _stmt_stack[-1].append(value_936)
                            value_937 = _Cell(1.0)
                            _stmt_stack[-1].append(value_937)
                            value_938 = _Cell("registration=>{this.register(registration)}")
                            _stmt_stack[-1].append(value_938)
                            value_939 = _Cell(False)
                            _stmt_stack[-1].append(value_939)
                            value_940 = _Cell(True)
                            _stmt_stack[-1].append(value_940)
                            value_941 = local_t2p_l15552_97cb0d4bdc_0.get()
                            _stmt_stack[-1].append(value_941)
                            value_942 = _Cell(value_941)
                            _stmt_stack[-1].append(value_942)
                            value_943 = local_t2p_l15569_ce809cf119_17.get()
                            _stmt_stack[-1].append(value_943)
                            value_944 = _Cell(value_943)
                            _stmt_stack[-1].append(value_944)
                            def value_945(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_call_24671____a9b5d2dcca(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_946 = capture0.get()
                                    value_947 = _Cell(value_946)
                                    value_948 = capture1.get()
                                    value_949 = _storage._copy_e18b50ad06c684(value_948, True)
                                    value_950 = _Cell(value_949)
                                    return value_945(value_947, value_950)
                                return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_call_24671____a9b5d2dcca, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_call_24671____a9b5d2dcca), (state, capture0, capture1,))
                            value_951 = _roots.keep(value_945(value_942, value_944))
                            value_952 = _Cell(value_951)
                            _stmt_stack[-1].append(value_952)
                            value_953 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_936, value_937, value_938, value_939, value_940, value_952)
                            _stmt_stack[-1].append(value_953)
                            local_t2p_l15644_53c01f9f21_953 = value_953
                            _roots.scopes[-1].append(local_t2p_l15644_53c01f9f21_953)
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
                            value_955 = local_t2p_l15642_433503b4f2_931
                            value_956 = _Cell(value_955)
                            _stmt_stack[-1].append(value_956)
                            value_957 = local_t2p_l15643_f715c0d0b2_934
                            value_958 = _Cell(value_957)
                            _stmt_stack[-1].append(value_958)
                            value_959 = local_t2p_l15644_53c01f9f21_953
                            value_960 = _Cell(value_959)
                            _stmt_stack[-1].append(value_960)
                            value_961 = _Cell(True)
                            _stmt_stack[-1].append(value_961)
                            value_962 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_956, value_958, value_960, value_961)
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
                        value_963 = local_t2p_l15644_53c01f9f21_953
                        value_964 = value_963
                    value_965 = _roots.keep(value_964)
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_966 = local_t2p_l15570_4c799580cf_18.get()
                        _stmt_stack[-1].append(value_966)
                        value_967 = _Cell(value_966)
                        _stmt_stack[-1].append(value_967)
                        value_968 = _Cell("staticModules")
                        _stmt_stack[-1].append(value_968)
                        value_969 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_967, value_968)
                        _stmt_stack[-1].append(value_969)
                        value_970 = _Cell(value_969)
                        _stmt_stack[-1].append(value_970)
                        value_971 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_970)
                        _stmt_stack[-1].append(value_971)
                        local_t2p_l15645_1066a793ff_971 = _roots.bind(_Cell(value_971))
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
                        value_973 = local_t2p_l15645_1066a793ff_971.get()
                        _stmt_stack[-1].append(value_973)
                        value_974 = _Cell(value_973)
                        _stmt_stack[-1].append(value_974)
                        value_975 = _Cell(0.0)
                        _stmt_stack[-1].append(value_975)
                        value_976 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_974, value_975)
                        local_t2p_l15646_0420f937cf_976 = value_976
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
                    with _roots.heap.statement_context:
                        value_978 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_980 = local_t2p_l15646_0420f937cf_976
                                            value_981 = value_980 >= 0.0
                                            value_982 = value_981
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_982:
                                            break
                                        try:
                                            def value_983():
                                                nonlocal local_t2p_l15646_0420f937cf_976
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_984 = local_t2p_l15645_1066a793ff_971.get()
                                                        _stmt_stack[-1].append(value_984)
                                                        value_985 = _Cell(value_984)
                                                        _stmt_stack[-1].append(value_985)
                                                        value_986 = local_t2p_l15646_0420f937cf_976
                                                        value_987 = _Cell(value_986)
                                                        _stmt_stack[-1].append(value_987)
                                                        value_988 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_985, value_987)
                                                        _stmt_stack[-1].append(value_988)
                                                        local_t2p_l15647_8ccd85b575_988 = value_988
                                                        _roots.scopes[-1].append(local_t2p_l15647_8ccd85b575_988)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_990 = local_t2p_l15569_ce809cf119_17.get()
                                                                _stmt_stack[-1].append(value_990)
                                                                value_991 = _Cell(value_990)
                                                                _stmt_stack[-1].append(value_991)
                                                                value_992 = _Cell("staticIds")
                                                                _stmt_stack[-1].append(value_992)
                                                                value_993 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_991, value_992)
                                                                _stmt_stack[-1].append(value_993)
                                                                local_t2p_l15648_5e25f77378_993 = value_993
                                                                _roots.scopes[-1].append(local_t2p_l15648_5e25f77378_993)
                                                            with _roots.heap.statement_context:
                                                                value_995 = local_t2p_l15648_5e25f77378_993
                                                                value_996 = _Cell(value_995)
                                                                _stmt_stack[-1].append(value_996)
                                                                value_997 = "add"
                                                                value_998 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_997,))
                                                                _stmt_stack[-1].append(value_998)
                                                                value_999 = _Cell(value_998)
                                                                _stmt_stack[-1].append(value_999)
                                                                value_1000 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_996, value_999)
                                                                _stmt_stack[-1].append(value_1000)
                                                                local_t2p_l15649_22a5d2fe79_1000 = value_1000
                                                                _roots.scopes[-1].append(local_t2p_l15649_22a5d2fe79_1000)
                                                            with _roots.heap.statement_context:
                                                                value_1002 = local_t2p_l15648_5e25f77378_993
                                                                value_1003 = _Cell(value_1002)
                                                                _stmt_stack[-1].append(value_1003)
                                                                value_1004 = local_t2p_l15649_22a5d2fe79_1000
                                                                value_1005 = _Cell(value_1004)
                                                                _stmt_stack[-1].append(value_1005)
                                                                value_1006 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1003, value_1005)
                                                                _stmt_stack[-1].append(value_1006)
                                                                local_t2p_l15650_10a9deff33_1006 = value_1006
                                                                _roots.scopes[-1].append(local_t2p_l15650_10a9deff33_1006)
                                                            value_1008 = local_t2p_l15650_10a9deff33_1006
                                                            value_1009 = _Cell(value_1008)
                                                            _stmt_stack[-1].append(value_1009)
                                                            value_1010 = local_t2p_l15648_5e25f77378_993
                                                            value_1011 = _Cell(value_1010)
                                                            _stmt_stack[-1].append(value_1011)
                                                            value_1012 = local_t2p_l15649_22a5d2fe79_1000
                                                            value_1013 = _Cell(value_1012)
                                                            _stmt_stack[-1].append(value_1013)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1014 = local_t2p_l15647_8ccd85b575_988
                                                                    value_1015 = _Cell(value_1014)
                                                                    _stmt_stack[-1].append(value_1015)
                                                                    value_1016 = _Cell("id")
                                                                    _stmt_stack[-1].append(value_1016)
                                                                    value_1017 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1015, value_1016)
                                                                    _stmt_stack[-1].append(value_1017)
                                                                    value_1018 = _Cell(value_1017)
                                                                    _stmt_stack[-1].append(value_1018)
                                                                    value_1019 = _roots.keep(_Vector([value_1018], 1))
                                                                    local_t2p_l15651_cce04dc444_1019 = _roots.bind(_Cell(value_1019))
                                                                value_1021 = _roots.keep(local_t2p_l15651_cce04dc444_1019)
                                                                value_1022 = value_1021
                                                            value_1023 = _Cell(value_1022)
                                                            _stmt_stack[-1].append(value_1023)
                                                            value_1024 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1009, value_1011, value_1013, value_1023)
                                                            _stmt_stack[-1].append(value_1024)
                                                            value_1025 = value_1024
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1026 = local_t2p_l15647_8ccd85b575_988
                                                                value_1027 = _Cell(value_1026)
                                                                _stmt_stack[-1].append(value_1027)
                                                                value_1028 = _Cell("id")
                                                                _stmt_stack[-1].append(value_1028)
                                                                value_1029 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1027, value_1028)
                                                                _stmt_stack[-1].append(value_1029)
                                                                value_1030 = _Cell(value_1029)
                                                                _stmt_stack[-1].append(value_1030)
                                                                value_1031 = local_t2p_l15587_46e673d9e3_291.get()
                                                                _stmt_stack[-1].append(value_1031)
                                                                value_1032 = _Cell(value_1031)
                                                                _stmt_stack[-1].append(value_1032)
                                                                value_1033 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1032)
                                                                _stmt_stack[-1].append(value_1033)
                                                                value_1034 = _Cell(value_1033)
                                                                _stmt_stack[-1].append(value_1034)
                                                                value_1035 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1030, value_1034)
                                                                value_1036 = value_1035
                                                                value_1037 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1036,))
                                                                _stmt_stack[-1].append(value_1037)
                                                                local_t2p_l15652_9f693c472e_1037 = value_1037
                                                                _roots.scopes[-1].append(local_t2p_l15652_9f693c472e_1037)
                                                            value_1039 = local_t2p_l15652_9f693c472e_1037
                                                            value_1040 = _Cell(value_1039)
                                                            _stmt_stack[-1].append(value_1040)
                                                            value_1041 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1040)
                                                            if value_1041:
                                                                value_1043 = local_t2p_l15647_8ccd85b575_988
                                                                value_1044 = _Cell(value_1043)
                                                                _stmt_stack[-1].append(value_1044)
                                                                value_1045 = _Cell("chunk")
                                                                _stmt_stack[-1].append(value_1045)
                                                                value_1046 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1044, value_1045)
                                                                _stmt_stack[-1].append(value_1046)
                                                                value_1047 = _Cell(value_1046)
                                                                _stmt_stack[-1].append(value_1047)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1048 = 0.0
                                                                        value_1049 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1048,))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_1050 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_1050)
                                                                    value_1051 = value_1050
                                                                value_1052 = _Cell(value_1051)
                                                                _stmt_stack[-1].append(value_1052)
                                                                value_1053 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1047, value_1052)
                                                                value_1054 = value_1053
                                                                value_1055 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1054,))
                                                                _stmt_stack[-1].append(value_1055)
                                                                value_1042 = value_1055
                                                            else:
                                                                value_1056 = local_t2p_l15652_9f693c472e_1037
                                                                value_1042 = value_1056
                                                            value_1057 = _roots.keep(value_1042)
                                                        value_1058 = _Cell(value_1057)
                                                        _stmt_stack[-1].append(value_1058)
                                                        value_1059 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1058)
                                                        if value_1059:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1060 = local_t2p_l15588_25cb01dca4_295.get()
                                                                _stmt_stack[-1].append(value_1060)
                                                                value_1061 = _Cell(value_1060)
                                                                _stmt_stack[-1].append(value_1061)
                                                                value_1062 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1061)
                                                                _stmt_stack[-1].append(value_1062)
                                                                local_t2p_l15653_d3eb63bd69_1062 = value_1062
                                                                _roots.scopes[-1].append(local_t2p_l15653_d3eb63bd69_1062)
                                                            with _roots.heap.statement_context:
                                                                value_1064 = local_t2p_l15653_d3eb63bd69_1062
                                                                value_1065 = _Cell(value_1064)
                                                                _stmt_stack[-1].append(value_1065)
                                                                value_1066 = "load"
                                                                value_1067 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1066,))
                                                                _stmt_stack[-1].append(value_1067)
                                                                value_1068 = _Cell(value_1067)
                                                                _stmt_stack[-1].append(value_1068)
                                                                value_1069 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1065, value_1068)
                                                                _stmt_stack[-1].append(value_1069)
                                                                local_t2p_l15654_b4e3e751c7_1069 = value_1069
                                                                _roots.scopes[-1].append(local_t2p_l15654_b4e3e751c7_1069)
                                                            with _roots.heap.statement_context:
                                                                value_1071 = local_t2p_l15653_d3eb63bd69_1062
                                                                value_1072 = _Cell(value_1071)
                                                                _stmt_stack[-1].append(value_1072)
                                                                value_1073 = local_t2p_l15654_b4e3e751c7_1069
                                                                value_1074 = _Cell(value_1073)
                                                                _stmt_stack[-1].append(value_1074)
                                                                value_1075 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1072, value_1074)
                                                                _stmt_stack[-1].append(value_1075)
                                                                local_t2p_l15655_3b823af92e_1075 = value_1075
                                                                _roots.scopes[-1].append(local_t2p_l15655_3b823af92e_1075)
                                                            value_1077 = local_t2p_l15655_3b823af92e_1075
                                                            value_1078 = _Cell(value_1077)
                                                            _stmt_stack[-1].append(value_1078)
                                                            value_1079 = local_t2p_l15653_d3eb63bd69_1062
                                                            value_1080 = _Cell(value_1079)
                                                            _stmt_stack[-1].append(value_1080)
                                                            value_1081 = local_t2p_l15654_b4e3e751c7_1069
                                                            value_1082 = _Cell(value_1081)
                                                            _stmt_stack[-1].append(value_1082)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1083 = local_t2p_l15647_8ccd85b575_988
                                                                    value_1084 = _Cell(value_1083)
                                                                    value_1085 = _Vector([value_1084], 1)
                                                                    local_t2p_l15656_c4221cfc3d_1085 = _roots.bind(_Cell(value_1085))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1087 = _roots.keep(local_t2p_l15656_c4221cfc3d_1085)
                                                                value_1088 = value_1087
                                                            value_1089 = _Cell(value_1088)
                                                            _stmt_stack[-1].append(value_1089)
                                                            value_1090 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1078, value_1080, value_1082, value_1089)
                                                            _stmt_stack[-1].append(value_1090)
                                                            value_1091 = value_1090
                                            value_983()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_1092():
                                                nonlocal local_t2p_l15646_0420f937cf_976
                                                _stmt_stack.append([])
                                                try:
                                                    value_1093 = local_t2p_l15645_1066a793ff_971.get()
                                                    _stmt_stack[-1].append(value_1093)
                                                    value_1094 = _Cell(value_1093)
                                                    _stmt_stack[-1].append(value_1094)
                                                    value_1095 = local_t2p_l15646_0420f937cf_976
                                                    value_1096 = value_1095 + 1.0
                                                    value_1097 = _Cell(value_1096)
                                                    _stmt_stack[-1].append(value_1097)
                                                    value_1098 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_1094, value_1097)
                                                    local_t2p_l15646_0420f937cf_976 = value_1098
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
                                            value_1092()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_979:
                                if value_979.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l15657_56cd966250_1098 = _roots.bind(_Cell(value_979.value))
                                        with _roots.heap.statement_context:
                                            value_1100 = None
                                            try:
                                                try:
                                                    def value_1102():
                                                        nonlocal local_t2p_l15646_0420f937cf_976
                                                        with _roots.heap.statement_context:
                                                            value_1103 = local_t2p_l15645_1066a793ff_971.get()
                                                            _stmt_stack[-1].append(value_1103)
                                                            value_1104 = _Cell(value_1103)
                                                            _stmt_stack[-1].append(value_1104)
                                                            value_1105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_1104)
                                                    value_1102()
                                                except _Thrown as value_1101:
                                                    if value_1101.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l15658_b7089aeee7_1105 = _roots.bind(_Cell(value_1101.value))
                                                    else:
                                                        raise
                                            except BaseException as value_1101:
                                                value_1100 = value_1101
                                            if not isinstance(value_1100, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_1100):
                                                        pass
                                                except BaseException as value_1101:
                                                    value_1100 = value_1101
                                            if value_1100 is not None:
                                                raise value_1100
                                        _stmt_stack.append([])
                                        try:
                                            value_1107 = local_t2p_l15657_56cd966250_1098.get()
                                            _stmt_stack[-1].append(value_1107)
                                            raise _Thrown("_exception_e18b50ad06c684", value_1107, True)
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
                                else:
                                    raise
                        except BaseException as value_979:
                            value_978 = value_979
                        if not isinstance(value_978, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_978):
                                    _stmt_stack.append([])
                                    try:
                                        value_1108 = local_t2p_l15645_1066a793ff_971.get()
                                        _stmt_stack[-1].append(value_1108)
                                        value_1109 = _Cell(value_1108)
                                        _stmt_stack[-1].append(value_1109)
                                        value_1110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_1109)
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
                            except BaseException as value_979:
                                value_978 = value_979
                        if value_978 is not None:
                            raise value_978
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1111 = local_t2p_l15589_86d1ef4321_299
                        value_1112 = _Cell(value_1111)
                        _stmt_stack[-1].append(value_1112)
                        value_1113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1112)
                        _stmt_stack[-1].append(value_1113)
                        value_1114 = _Cell(value_1113)
                        _stmt_stack[-1].append(value_1114)
                        value_1115 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_1114)
                        _stmt_stack[-1].append(value_1115)
                        local_t2p_l15659_77345c9bf7_1115 = _roots.bind(_Cell(value_1115))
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
                        value_1117 = local_t2p_l15659_77345c9bf7_1115.get()
                        _stmt_stack[-1].append(value_1117)
                        value_1118 = _Cell(value_1117)
                        _stmt_stack[-1].append(value_1118)
                        value_1119 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1119)
                        value_1120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_1118, value_1119)
                        local_t2p_l15660_b5c5074c32_1120 = value_1120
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
                    with _roots.heap.statement_context:
                        value_1122 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_1124 = local_t2p_l15660_b5c5074c32_1120
                                            value_1125 = value_1124 >= 0.0
                                            value_1126 = value_1125
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_1126:
                                            break
                                        try:
                                            def value_1127():
                                                nonlocal local_t2p_l15660_b5c5074c32_1120
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1128 = local_t2p_l15659_77345c9bf7_1115.get()
                                                        _stmt_stack[-1].append(value_1128)
                                                        value_1129 = _Cell(value_1128)
                                                        _stmt_stack[-1].append(value_1129)
                                                        value_1130 = local_t2p_l15660_b5c5074c32_1120
                                                        value_1131 = _Cell(value_1130)
                                                        _stmt_stack[-1].append(value_1131)
                                                        value_1132 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_1129, value_1131)
                                                        _stmt_stack[-1].append(value_1132)
                                                        local_t2p_l15661_ba0f70d529_1132 = value_1132
                                                        _roots.scopes[-1].append(local_t2p_l15661_ba0f70d529_1132)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1134 = local_t2p_l15588_25cb01dca4_295.get()
                                                                _stmt_stack[-1].append(value_1134)
                                                                value_1135 = _Cell(value_1134)
                                                                _stmt_stack[-1].append(value_1135)
                                                                value_1136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1135)
                                                                _stmt_stack[-1].append(value_1136)
                                                                local_t2p_l15662_0fcd5ee36a_1136 = value_1136
                                                                _roots.scopes[-1].append(local_t2p_l15662_0fcd5ee36a_1136)
                                                            with _roots.heap.statement_context:
                                                                value_1138 = local_t2p_l15662_0fcd5ee36a_1136
                                                                value_1139 = _Cell(value_1138)
                                                                _stmt_stack[-1].append(value_1139)
                                                                value_1140 = "load"
                                                                value_1141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1140,))
                                                                _stmt_stack[-1].append(value_1141)
                                                                value_1142 = _Cell(value_1141)
                                                                _stmt_stack[-1].append(value_1142)
                                                                value_1143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1139, value_1142)
                                                                _stmt_stack[-1].append(value_1143)
                                                                local_t2p_l15663_a2a8965ac4_1143 = value_1143
                                                                _roots.scopes[-1].append(local_t2p_l15663_a2a8965ac4_1143)
                                                            with _roots.heap.statement_context:
                                                                value_1145 = local_t2p_l15662_0fcd5ee36a_1136
                                                                value_1146 = _Cell(value_1145)
                                                                _stmt_stack[-1].append(value_1146)
                                                                value_1147 = local_t2p_l15663_a2a8965ac4_1143
                                                                value_1148 = _Cell(value_1147)
                                                                _stmt_stack[-1].append(value_1148)
                                                                value_1149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1146, value_1148)
                                                                _stmt_stack[-1].append(value_1149)
                                                                local_t2p_l15664_6485c14499_1149 = value_1149
                                                                _roots.scopes[-1].append(local_t2p_l15664_6485c14499_1149)
                                                            value_1151 = local_t2p_l15664_6485c14499_1149
                                                            value_1152 = _Cell(value_1151)
                                                            _stmt_stack[-1].append(value_1152)
                                                            value_1153 = local_t2p_l15662_0fcd5ee36a_1136
                                                            value_1154 = _Cell(value_1153)
                                                            _stmt_stack[-1].append(value_1154)
                                                            value_1155 = local_t2p_l15663_a2a8965ac4_1143
                                                            value_1156 = _Cell(value_1155)
                                                            _stmt_stack[-1].append(value_1156)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1157 = local_t2p_l15661_ba0f70d529_1132
                                                                    value_1158 = _Cell(value_1157)
                                                                    value_1159 = _Vector([value_1158], 1)
                                                                    local_t2p_l15665_63e135fa8c_1159 = _roots.bind(_Cell(value_1159))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1161 = _roots.keep(local_t2p_l15665_63e135fa8c_1159)
                                                                value_1162 = value_1161
                                                            value_1163 = _Cell(value_1162)
                                                            _stmt_stack[-1].append(value_1163)
                                                            value_1164 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1152, value_1154, value_1156, value_1163)
                                                            _stmt_stack[-1].append(value_1164)
                                                            value_1165 = value_1164
                                            value_1127()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_1166():
                                                nonlocal local_t2p_l15660_b5c5074c32_1120
                                                _stmt_stack.append([])
                                                try:
                                                    value_1167 = local_t2p_l15659_77345c9bf7_1115.get()
                                                    _stmt_stack[-1].append(value_1167)
                                                    value_1168 = _Cell(value_1167)
                                                    _stmt_stack[-1].append(value_1168)
                                                    value_1169 = local_t2p_l15660_b5c5074c32_1120
                                                    value_1170 = value_1169 + 1.0
                                                    value_1171 = _Cell(value_1170)
                                                    _stmt_stack[-1].append(value_1171)
                                                    value_1172 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_1168, value_1171)
                                                    local_t2p_l15660_b5c5074c32_1120 = value_1172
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
                                            value_1166()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_1123:
                                if value_1123.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l15666_e28b2ed1fc_1172 = _roots.bind(_Cell(value_1123.value))
                                        with _roots.heap.statement_context:
                                            value_1174 = None
                                            try:
                                                try:
                                                    def value_1176():
                                                        nonlocal local_t2p_l15660_b5c5074c32_1120
                                                        with _roots.heap.statement_context:
                                                            value_1177 = local_t2p_l15659_77345c9bf7_1115.get()
                                                            _stmt_stack[-1].append(value_1177)
                                                            value_1178 = _Cell(value_1177)
                                                            _stmt_stack[-1].append(value_1178)
                                                            value_1179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_1178)
                                                    value_1176()
                                                except _Thrown as value_1175:
                                                    if value_1175.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l15667_8aef02d8b3_1179 = _roots.bind(_Cell(value_1175.value))
                                                    else:
                                                        raise
                                            except BaseException as value_1175:
                                                value_1174 = value_1175
                                            if not isinstance(value_1174, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_1174):
                                                        pass
                                                except BaseException as value_1175:
                                                    value_1174 = value_1175
                                            if value_1174 is not None:
                                                raise value_1174
                                        _stmt_stack.append([])
                                        try:
                                            value_1181 = local_t2p_l15666_e28b2ed1fc_1172.get()
                                            _stmt_stack[-1].append(value_1181)
                                            raise _Thrown("_exception_e18b50ad06c684", value_1181, True)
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
                                else:
                                    raise
                        except BaseException as value_1123:
                            value_1122 = value_1123
                        if not isinstance(value_1122, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1122):
                                    _stmt_stack.append([])
                                    try:
                                        value_1182 = local_t2p_l15659_77345c9bf7_1115.get()
                                        _stmt_stack[-1].append(value_1182)
                                        value_1183 = _Cell(value_1182)
                                        _stmt_stack[-1].append(value_1183)
                                        value_1184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_1183)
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
                            except BaseException as value_1123:
                                value_1122 = value_1123
                        if value_1122 is not None:
                            raise value_1122
            _stmt_stack.append([])
            try:
                value_1185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1185)
                raise _Return(value_1185)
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

_linked_fn_boot_1_script_src_mjs_t2p_construct_2295_4254f56188 = False
def fn_boot_1_script_src_mjs_t2p_construct_2295_4254f56188(state, local_t2p_l15668_7c7d1be988_0, local_t2p_l15669_c489760007_1, local_t2p_l15670_5cb47a9bf8_2, local_t2p_l15671_58696881f8_3, local_t2p_l15672_1cd53547f9_4, local_t2p_l15673_9f3504c911_5, local_t2p_l15674_9cd45693e1_6, local_t2p_l15675_8107ccae41_7, local_t2p_l15676_f86e0bbfbf_8, local_t2p_l15677_beb934ef2b_9, local_t2p_l15678_07023f9996_10, local_t2p_l15679_8f62780cb0_11, local_t2p_l15680_08e7a547d0_12, local_t2p_l15681_5fc13276eb_13, local_t2p_l15682_5cb8ae5978_14, local_t2p_l15683_687459522e_15, local_t2p_l15684_0c4c7f857b_16, local_t2p_l15685_93aa09abeb_17, local_t2p_l15686_3863e42970_18, local_t2p_l15687_31204729a1_19):
    "Generated function: fn_boot_1_script_src_mjs_t2p_construct_2295_4254f56188"
    global _linked_fn_boot_1_script_src_mjs_t2p_construct_2295_4254f56188, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_construct_2295_4254f56188:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_construct_2295_4254f56188 = True
    with state._heap.frame(state, (local_t2p_l15668_7c7d1be988_0, local_t2p_l15669_c489760007_1, local_t2p_l15670_5cb47a9bf8_2, local_t2p_l15671_58696881f8_3, local_t2p_l15672_1cd53547f9_4, local_t2p_l15673_9f3504c911_5, local_t2p_l15674_9cd45693e1_6, local_t2p_l15675_8107ccae41_7, local_t2p_l15676_f86e0bbfbf_8, local_t2p_l15677_beb934ef2b_9, local_t2p_l15678_07023f9996_10, local_t2p_l15679_8f62780cb0_11, local_t2p_l15680_08e7a547d0_12, local_t2p_l15681_5fc13276eb_13, local_t2p_l15682_5cb8ae5978_14, local_t2p_l15683_687459522e_15, local_t2p_l15684_0c4c7f857b_16, local_t2p_l15685_93aa09abeb_17, local_t2p_l15686_3863e42970_18, local_t2p_l15687_31204729a1_19,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l15668_7c7d1be988_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l15669_c489760007_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l15670_5cb47a9bf8_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l15671_58696881f8_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l15672_1cd53547f9_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l15673_9f3504c911_5.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l15674_9cd45693e1_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l15675_8107ccae41_7.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l15676_f86e0bbfbf_8.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l15677_beb934ef2b_9.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l15678_07023f9996_10.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l15679_8f62780cb0_11.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l15680_08e7a547d0_12.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l15681_5fc13276eb_13.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l15682_5cb8ae5978_14.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l15683_687459522e_15.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l15684_0c4c7f857b_16.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l15685_93aa09abeb_17.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l15686_3863e42970_18.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(0.0)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l15687_31204729a1_19.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = fn_boot_1_script_src_mjs_t2p_ctor_22958____736304fd9b(state, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_61, value_63)
                _stmt_stack[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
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
