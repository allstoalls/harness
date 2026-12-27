# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_window_drag_reca_d288c53825 = False
def fn_packages_client_web_src_window_drag_reca_d288c53825(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_d288c53825"
    global _linked_fn_packages_client_web_src_window_drag_reca_d288c53825, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_d288c53825:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_d288c53825 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("doc")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l5_b0cb50bf84_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = _Cell("scheduleFrame")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l6_67104717c4_11 = value_11
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = _Cell("watchBox")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l7_cf2c831fd4_15 = value_15
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("geometry")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l8_73d7c64049_19 = value_19
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = _Cell("boxes")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l9_48b1474cb7_23 = value_23
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = _Cell("scheduled")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l10_bfb1783f2d_27 = value_27
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = _Cell("disposed")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l11_3de17e38ad_31 = value_31
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = _Cell("cancelPending")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l12_ce5cecb714_35 = value_35
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = _Cell("grace")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l13_7c5e0b83ce_39 = value_39
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = _Cell("measure")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(False)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l14_1e0578a88a_43 = value_43
                _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = _Cell("arm")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l15_c11a0aeb31_47 = value_47
                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_47)
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = _Cell("schedule")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(False)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l16_0ee134e0ea_51 = value_51
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_51)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = _Cell("watchBoxes")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(False)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                local_t2p_l17_abcbcd630c_55 = value_55
                _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = _Cell("movesRows")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(False)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l18_8601e4b9fd_59 = value_59
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_59)
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = _Cell("onMotion")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(False)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                local_t2p_l19_4c1a73dcb3_63 = _roots.bind(_Cell(value_63))
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = _Cell("observer")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                local_t2p_l20_414de710bd_67 = value_67
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_67)
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l5_b0cb50bf84_7.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l4_683efe3e44_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("document")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_75)
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l5_b0cb50bf84_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("documentElement")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("dataset")
                _stmt_stack[-1].append(value_84)
                value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_83, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("platform")
                _stmt_stack[-1].append(value_87)
                value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = "darwin"
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_90,))
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_89, value_92)
                value_94 = not (value_93)
                value_95 = value_94
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_95,))
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_97)
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = _Cell("")
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(0.0)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("")
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(False)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(True)
                        _stmt_stack[-1].append(value_103)
                        def value_104():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_packages_client_web_src_window_drag_reca_b7827cd4fe(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_104()
                            return _Function(fn_packages_client_web_src_window_drag_reca_b7827cd4fe, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_b7827cd4fe), (state, ))
                        value_105 = _roots.keep(value_104())
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_99, value_100, value_101, value_102, value_103, value_106)
                        _stmt_stack[-1].append(value_107)
                        raise _Return(value_107)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_108 = local_t2p_l6_67104717c4_11
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("scheduleFrame")
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_111, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l21_5df930dc86_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l21_5df930dc86_113)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_115 = local_t2p_l21_5df930dc86_113
                    value_116 = value_115.tag
                    value_117 = value_116 == 0
                    value_118 = value_117
                    if not value_117:
                        value_119 = local_t2p_l21_5df930dc86_113
                        value_120 = value_119.tag
                        value_121 = value_120 == 1
                        value_118 = value_121
                    if value_118:
                        value_123 = _Cell("packages_client_web_src_window_drag_recall_ts:9457")
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell("defaultScheduleFrame")
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(1.0)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell("")
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(True)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(True)
                        _stmt_stack[-1].append(value_128)
                        def value_129():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_packages_client_web_src_window_drag_reca_82f38c6813(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_129()
                            return _Function(fn_packages_client_web_src_window_drag_reca_82f38c6813, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_82f38c6813), (state, ))
                        value_130 = _roots.keep(value_129())
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_123, value_124, value_125, value_126, value_127, value_128, value_131)
                        _stmt_stack[-1].append(value_132)
                        value_122 = value_132
                    else:
                        value_133 = local_t2p_l21_5df930dc86_113
                        value_122 = value_133
                    value_134 = _roots.keep(value_122)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_135)
            except (_Return, _Thrown) as _stmt_error:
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
                value_137 = local_t2p_l7_cf2c831fd4_15
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_139 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("watchBox")
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_140, value_141)
                        _stmt_stack[-1].append(value_142)
                        local_t2p_l22_ac72df1520_142 = value_142
                        _roots.scopes[-1].append(local_t2p_l22_ac72df1520_142)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_144 = local_t2p_l22_ac72df1520_142
                    value_145 = value_144.tag
                    value_146 = value_145 == 0
                    value_147 = value_146
                    if not value_146:
                        value_148 = local_t2p_l22_ac72df1520_142
                        value_149 = value_148.tag
                        value_150 = value_149 == 1
                        value_147 = value_150
                    if value_147:
                        value_152 = _Cell("packages_client_web_src_window_drag_recall_ts:9694")
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell("defaultWatchBox")
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(2.0)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell("")
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(True)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(True)
                        _stmt_stack[-1].append(value_157)
                        def value_158():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_packages_client_web_src_window_drag_reca_01078f1a5d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_158()
                            return _Function(fn_packages_client_web_src_window_drag_reca_01078f1a5d, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_01078f1a5d), (state, ))
                        value_159 = _roots.keep(value_158())
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_152, value_153, value_154, value_155, value_156, value_157, value_160)
                        _stmt_stack[-1].append(value_161)
                        value_151 = value_161
                    else:
                        value_162 = local_t2p_l22_ac72df1520_142
                        value_151 = value_162
                    value_163 = _roots.keep(value_151)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_138, value_164)
            except (_Return, _Thrown) as _stmt_error:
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
                value_166 = local_t2p_l8_73d7c64049_19
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell("Map")
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(True)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_168, value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                with _roots.heap.scope_context:
                    try:
                        value_172 = _Vector([], 0)
                        local_t2p_l23_70c7383ef8_172 = _roots.bind(_Cell(value_172))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_174 = _roots.keep(local_t2p_l23_70c7383ef8_172)
                    value_175 = value_174
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_171, value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_178)
            except (_Return, _Thrown) as _stmt_error:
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
                value_180 = local_t2p_l9_48b1474cb7_23
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("Map")
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(True)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_182, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                with _roots.heap.scope_context:
                    try:
                        value_186 = _Vector([], 0)
                        local_t2p_l24_80c640f929_186 = _roots.bind(_Cell(value_186))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_188 = _roots.keep(local_t2p_l24_80c640f929_186)
                    value_189 = value_188
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_185, value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_192)
            except (_Return, _Thrown) as _stmt_error:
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
                value_194 = local_t2p_l10_bfb1783f2d_27
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = False
                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_196,))
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_195, value_198)
            except (_Return, _Thrown) as _stmt_error:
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
                value_200 = local_t2p_l11_3de17e38ad_31
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = False
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_202,))
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_201, value_204)
            except (_Return, _Thrown) as _stmt_error:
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
                value_206 = local_t2p_l12_ce5cecb714_35
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_207, value_209)
            except (_Return, _Thrown) as _stmt_error:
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
                value_211 = local_t2p_l13_7c5e0b83ce_39
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = 0.0
                value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_213,))
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_212, value_215)
            except (_Return, _Thrown) as _stmt_error:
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
                value_217 = local_t2p_l14_1e0578a88a_43
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell("measure")
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell(0.0)
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell("")
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(False)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(True)
                _stmt_stack[-1].append(value_223)
                value_224 = local_t2p_l5_b0cb50bf84_7.get()
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = local_t2p_l8_73d7c64049_19
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = local_t2p_l13_7c5e0b83ce_39
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = local_t2p_l16_0ee134e0ea_51
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = local_t2p_l17_abcbcd630c_55
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                def value_234(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return fn_packages_client_web_src_window_drag_reca_017203ed7c(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_235 = capture0.get()
                        value_236 = _Cell(value_235)
                        value_237 = capture1.get()
                        value_238 = _Cell(value_237)
                        value_239 = capture2.get()
                        value_240 = _Cell(value_239)
                        value_241 = capture3.get()
                        value_242 = _Cell(value_241)
                        value_243 = capture4.get()
                        value_244 = _Cell(value_243)
                        return value_234(value_236, value_238, value_240, value_242, value_244)
                    return _Function(fn_packages_client_web_src_window_drag_reca_017203ed7c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_017203ed7c), (state, capture0, capture1, capture2, capture3, capture4,))
                value_245 = _roots.keep(value_234(value_225, value_227, value_229, value_231, value_233))
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_219, value_220, value_221, value_222, value_223, value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_218, value_248)
            except (_Return, _Thrown) as _stmt_error:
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
                value_250 = local_t2p_l15_c11a0aeb31_47
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell("arm")
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(0.0)
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell("")
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(False)
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell(True)
                _stmt_stack[-1].append(value_256)
                value_257 = local_t2p_l13_7c5e0b83ce_39
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = local_t2p_l16_0ee134e0ea_51
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                def value_261(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_packages_client_web_src_window_drag_reca_90d2e40c75(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_262 = capture0.get()
                        value_263 = _Cell(value_262)
                        value_264 = capture1.get()
                        value_265 = _Cell(value_264)
                        return value_261(value_263, value_265)
                    return _Function(fn_packages_client_web_src_window_drag_reca_90d2e40c75, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_90d2e40c75), (state, capture0, capture1,))
                value_266 = _roots.keep(value_261(value_258, value_260))
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_252, value_253, value_254, value_255, value_256, value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_251, value_269)
            except (_Return, _Thrown) as _stmt_error:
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
                value_271 = local_t2p_l16_0ee134e0ea_51
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell("schedule")
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell(0.0)
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell("")
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(False)
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(True)
                _stmt_stack[-1].append(value_277)
                value_278 = local_t2p_l6_67104717c4_11
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = local_t2p_l10_bfb1783f2d_27
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = local_t2p_l11_3de17e38ad_31
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = local_t2p_l12_ce5cecb714_35
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = local_t2p_l14_1e0578a88a_43
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                def value_288(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return fn_packages_client_web_src_window_drag_reca_5f564641c4(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_289 = capture0.get()
                        value_290 = _Cell(value_289)
                        value_291 = capture1.get()
                        value_292 = _Cell(value_291)
                        value_293 = capture2.get()
                        value_294 = _Cell(value_293)
                        value_295 = capture3.get()
                        value_296 = _Cell(value_295)
                        value_297 = capture4.get()
                        value_298 = _Cell(value_297)
                        return value_288(value_290, value_292, value_294, value_296, value_298)
                    return _Function(fn_packages_client_web_src_window_drag_reca_5f564641c4, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_5f564641c4), (state, capture0, capture1, capture2, capture3, capture4,))
                value_299 = _roots.keep(value_288(value_279, value_281, value_283, value_285, value_287))
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_273, value_274, value_275, value_276, value_277, value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_272, value_302)
            except (_Return, _Thrown) as _stmt_error:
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
                value_304 = local_t2p_l17_abcbcd630c_55
                value_305 = _Cell(value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell("watchBoxes")
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell(1.0)
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell("")
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(False)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell(True)
                _stmt_stack[-1].append(value_310)
                value_311 = local_t2p_l7_cf2c831fd4_15
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = local_t2p_l9_48b1474cb7_23
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = local_t2p_l15_c11a0aeb31_47
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                def value_317(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn_packages_client_web_src_window_drag_reca_c7709f6ae8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_318 = capture0.get()
                        value_319 = _Cell(value_318)
                        value_320 = capture1.get()
                        value_321 = _Cell(value_320)
                        value_322 = capture2.get()
                        value_323 = _Cell(value_322)
                        return value_317(value_319, value_321, value_323)
                    return _Function(fn_packages_client_web_src_window_drag_reca_c7709f6ae8, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_c7709f6ae8), (state, capture0, capture1, capture2,))
                value_324 = _roots.keep(value_317(value_312, value_314, value_316))
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_306, value_307, value_308, value_309, value_310, value_325)
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_305, value_327)
            except (_Return, _Thrown) as _stmt_error:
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
                value_329 = local_t2p_l18_8601e4b9fd_59
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = _Cell("movesRows")
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell(1.0)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell("")
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(False)
                _stmt_stack[-1].append(value_334)
                value_335 = _Cell(True)
                _stmt_stack[-1].append(value_335)
                def value_336():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_web_src_window_drag_reca_f1d595c6e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_336()
                    return _Function(fn_packages_client_web_src_window_drag_reca_f1d595c6e3, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_f1d595c6e3), (state, ))
                value_337 = _roots.keep(value_336())
                value_338 = _Cell(value_337)
                _stmt_stack[-1].append(value_338)
                value_339 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_331, value_332, value_333, value_334, value_335, value_338)
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_330, value_340)
            except (_Return, _Thrown) as _stmt_error:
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
                value_342 = local_t2p_l19_4c1a73dcb3_63.get()
                _stmt_stack[-1].append(value_342)
                value_343 = _Cell(value_342)
                _stmt_stack[-1].append(value_343)
                value_344 = _Cell("onMotion")
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell(1.0)
                _stmt_stack[-1].append(value_345)
                value_346 = _Cell("")
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(False)
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell(True)
                _stmt_stack[-1].append(value_348)
                value_349 = local_t2p_l15_c11a0aeb31_47
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = local_t2p_l18_8601e4b9fd_59
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                def value_353(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_packages_client_web_src_window_drag_reca_554d13a83c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_354 = capture0.get()
                        value_355 = _Cell(value_354)
                        value_356 = capture1.get()
                        value_357 = _Cell(value_356)
                        return value_353(value_355, value_357)
                    return _Function(fn_packages_client_web_src_window_drag_reca_554d13a83c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_554d13a83c), (state, capture0, capture1,))
                value_358 = _roots.keep(value_353(value_350, value_352))
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_344, value_345, value_346, value_347, value_348, value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_343, value_361)
            except (_Return, _Thrown) as _stmt_error:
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
                value_363 = local_t2p_l20_414de710bd_67
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = _Cell("MutationObserver")
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell(True)
                _stmt_stack[-1].append(value_366)
                value_367 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_365, value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_369 = _Cell("")
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(1.0)
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell("")
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(False)
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell(True)
                        _stmt_stack[-1].append(value_373)
                        value_374 = local_t2p_l8_73d7c64049_19
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = local_t2p_l15_c11a0aeb31_47
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        def value_378(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_packages_client_web_src_window_drag_reca_198c670363(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_379 = capture0.get()
                                value_380 = _Cell(value_379)
                                value_381 = capture1.get()
                                value_382 = _Cell(value_381)
                                return value_378(value_380, value_382)
                            return _Function(fn_packages_client_web_src_window_drag_reca_198c670363, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_198c670363), (state, capture0, capture1,))
                        value_383 = _roots.keep(value_378(value_375, value_377))
                        value_384 = _Cell(value_383)
                        _stmt_stack[-1].append(value_384)
                        value_385 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_369, value_370, value_371, value_372, value_373, value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = _Cell(value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = _roots.keep(_Vector([value_386], 1))
                        local_t2p_l25_e68f9c066f_387 = _roots.bind(_Cell(value_387))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_389 = _roots.keep(local_t2p_l25_e68f9c066f_387)
                    value_390 = value_389
                value_391 = _Cell(value_390)
                _stmt_stack[-1].append(value_391)
                value_392 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_368, value_391)
                _stmt_stack[-1].append(value_392)
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                value_394 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_364, value_393)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_395 = local_t2p_l20_414de710bd_67
                        value_396 = _Cell(value_395)
                        _stmt_stack[-1].append(value_396)
                        value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396)
                        _stmt_stack[-1].append(value_397)
                        local_t2p_l26_3953cfda15_397 = value_397
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_397)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_399 = local_t2p_l26_3953cfda15_397
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = "observe"
                        value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_401,))
                        _stmt_stack[-1].append(value_402)
                        value_403 = _Cell(value_402)
                        _stmt_stack[-1].append(value_403)
                        value_404 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_400, value_403)
                        _stmt_stack[-1].append(value_404)
                        local_t2p_l27_bbe1d21ecf_404 = value_404
                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_404)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_406 = local_t2p_l26_3953cfda15_397
                        value_407 = _Cell(value_406)
                        _stmt_stack[-1].append(value_407)
                        value_408 = local_t2p_l27_bbe1d21ecf_404
                        value_409 = _Cell(value_408)
                        _stmt_stack[-1].append(value_409)
                        value_410 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_407, value_409)
                        _stmt_stack[-1].append(value_410)
                        local_t2p_l28_fa5f01525c_410 = value_410
                        _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_410)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_412 = local_t2p_l28_fa5f01525c_410
                    value_413 = _Cell(value_412)
                    _stmt_stack[-1].append(value_413)
                    value_414 = local_t2p_l26_3953cfda15_397
                    value_415 = _Cell(value_414)
                    _stmt_stack[-1].append(value_415)
                    value_416 = local_t2p_l27_bbe1d21ecf_404
                    value_417 = _Cell(value_416)
                    _stmt_stack[-1].append(value_417)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_418 = local_t2p_l5_b0cb50bf84_7.get()
                            _stmt_stack[-1].append(value_418)
                            value_419 = _Cell(value_418)
                            _stmt_stack[-1].append(value_419)
                            value_420 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_419)
                            _stmt_stack[-1].append(value_420)
                            value_421 = _Cell(value_420)
                            _stmt_stack[-1].append(value_421)
                            value_422 = _Cell("body")
                            _stmt_stack[-1].append(value_422)
                            value_423 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_421, value_422)
                            _stmt_stack[-1].append(value_423)
                            value_424 = _Cell(value_423)
                            _stmt_stack[-1].append(value_424)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_425 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_425)
                                    local_t2p_l29_4c5d1997b2_425 = value_425
                                    _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_425)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_427 = local_t2p_l29_4c5d1997b2_425
                                    value_428 = _Cell(value_427)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = _Cell("subtree")
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = True
                                    value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_430,))
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = _Cell(value_431)
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_428, value_429, value_432)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_434 = local_t2p_l29_4c5d1997b2_425
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = _Cell("childList")
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = True
                                    value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_437,))
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = _Cell(value_438)
                                    _stmt_stack[-1].append(value_439)
                                    value_440 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_435, value_436, value_439)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_441 = local_t2p_l29_4c5d1997b2_425
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = _Cell("attributes")
                                    _stmt_stack[-1].append(value_443)
                                    value_444 = True
                                    value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_444,))
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = _Cell(value_445)
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_442, value_443, value_446)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_448 = local_t2p_l29_4c5d1997b2_425
                                    value_449 = _Cell(value_448)
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = _Cell("characterData")
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = True
                                    value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_451,))
                                    _stmt_stack[-1].append(value_452)
                                    value_453 = _Cell(value_452)
                                    _stmt_stack[-1].append(value_453)
                                    value_454 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_449, value_450, value_453)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_455 = local_t2p_l29_4c5d1997b2_425
                                value_456 = value_455
                            value_457 = _Cell(value_456)
                            _stmt_stack[-1].append(value_457)
                            value_458 = _roots.keep(_Vector([value_424, value_457], 2))
                            local_t2p_l30_f4b3324412_458 = _roots.bind(_Cell(value_458))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_460 = _roots.keep(local_t2p_l30_f4b3324412_458)
                        value_461 = value_460
                    value_462 = _Cell(value_461)
                    _stmt_stack[-1].append(value_462)
                    value_463 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_413, value_415, value_417, value_462)
                    _stmt_stack[-1].append(value_463)
                    value_464 = value_463
            except (_Return, _Thrown) as _stmt_error:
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
                        value_465 = state.global_packages_client_web_src_window_drag_reca_2bcffdbe4e.get()
                        _stmt_stack[-1].append(value_465)
                        value_466 = _Cell(value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = _Cell("MOTION_EVENTS")
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_466, value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = _Cell(value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_469)
                        _stmt_stack[-1].append(value_470)
                        local_t2p_l31_c45a39a612_470 = _roots.bind(_Cell(value_470))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_472 = local_t2p_l31_c45a39a612_470.get()
                        _stmt_stack[-1].append(value_472)
                        value_473 = _Cell(value_472)
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell(0.0)
                        _stmt_stack[-1].append(value_474)
                        value_475 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_473, value_474)
                        local_t2p_l32_adacdc6612_475 = value_475
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_477 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_479 = local_t2p_l32_adacdc6612_475
                                            value_480 = value_479 >= 0.0
                                            value_481 = value_480
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_481:
                                            break
                                        try:
                                            def value_482():
                                                nonlocal local_t2p_l32_adacdc6612_475
                                                _stmt_stack.append([])
                                                try:
                                                    value_483 = local_t2p_l31_c45a39a612_470.get()
                                                    _stmt_stack[-1].append(value_483)
                                                    value_484 = _Cell(value_483)
                                                    _stmt_stack[-1].append(value_484)
                                                    value_485 = local_t2p_l32_adacdc6612_475
                                                    value_486 = _Cell(value_485)
                                                    _stmt_stack[-1].append(value_486)
                                                    value_487 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_484, value_486)
                                                    _stmt_stack[-1].append(value_487)
                                                    value_488 = _Cell(value_487)
                                                    _stmt_stack[-1].append(value_488)
                                                    value_489 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_488)
                                                    local_t2p_l33_2273933e52_489 = value_489
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                        with _roots.heap.statement_context:
                                                            value_491 = local_t2p_l5_b0cb50bf84_7.get()
                                                            _stmt_stack[-1].append(value_491)
                                                            value_492 = _Cell(value_491)
                                                            _stmt_stack[-1].append(value_492)
                                                            value_493 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_492)
                                                            _stmt_stack[-1].append(value_493)
                                                            local_t2p_l34_ff37ecc8ca_493 = value_493
                                                            _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_493)
                                                        with _roots.heap.statement_context:
                                                            value_495 = local_t2p_l34_ff37ecc8ca_493
                                                            value_496 = _Cell(value_495)
                                                            _stmt_stack[-1].append(value_496)
                                                            value_497 = "addEventListener"
                                                            value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_497,))
                                                            _stmt_stack[-1].append(value_498)
                                                            value_499 = _Cell(value_498)
                                                            _stmt_stack[-1].append(value_499)
                                                            value_500 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_496, value_499)
                                                            _stmt_stack[-1].append(value_500)
                                                            local_t2p_l35_b2aa569bbd_500 = value_500
                                                            _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_500)
                                                        with _roots.heap.statement_context:
                                                            value_502 = local_t2p_l34_ff37ecc8ca_493
                                                            value_503 = _Cell(value_502)
                                                            _stmt_stack[-1].append(value_503)
                                                            value_504 = local_t2p_l35_b2aa569bbd_500
                                                            value_505 = _Cell(value_504)
                                                            _stmt_stack[-1].append(value_505)
                                                            value_506 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_503, value_505)
                                                            _stmt_stack[-1].append(value_506)
                                                            local_t2p_l36_817f2a98e4_506 = value_506
                                                            _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_506)
                                                        value_508 = local_t2p_l36_817f2a98e4_506
                                                        value_509 = _Cell(value_508)
                                                        _stmt_stack[-1].append(value_509)
                                                        value_510 = local_t2p_l34_ff37ecc8ca_493
                                                        value_511 = _Cell(value_510)
                                                        _stmt_stack[-1].append(value_511)
                                                        value_512 = local_t2p_l35_b2aa569bbd_500
                                                        value_513 = _Cell(value_512)
                                                        _stmt_stack[-1].append(value_513)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_514 = local_t2p_l33_2273933e52_489
                                                                value_515 = value_514
                                                                value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_515,))
                                                                _stmt_stack[-1].append(value_516)
                                                                value_517 = _Cell(value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = local_t2p_l19_4c1a73dcb3_63.get()
                                                                _stmt_stack[-1].append(value_518)
                                                                value_519 = _Cell(value_518)
                                                                _stmt_stack[-1].append(value_519)
                                                                value_520 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_519)
                                                                _stmt_stack[-1].append(value_520)
                                                                value_521 = _Cell(value_520)
                                                                _stmt_stack[-1].append(value_521)
                                                                value_522 = True
                                                                value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_522,))
                                                                _stmt_stack[-1].append(value_523)
                                                                value_524 = _Cell(value_523)
                                                                _stmt_stack[-1].append(value_524)
                                                                value_525 = _roots.keep(_Vector([value_517, value_521, value_524], 3))
                                                                local_t2p_l37_91a9f6584d_525 = _roots.bind(_Cell(value_525))
                                                            value_527 = _roots.keep(local_t2p_l37_91a9f6584d_525)
                                                            value_528 = value_527
                                                        value_529 = _Cell(value_528)
                                                        _stmt_stack[-1].append(value_529)
                                                        value_530 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_509, value_511, value_513, value_529)
                                                        _stmt_stack[-1].append(value_530)
                                                        value_531 = value_530
                                            value_482()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_532():
                                                nonlocal local_t2p_l32_adacdc6612_475
                                                _stmt_stack.append([])
                                                try:
                                                    value_533 = local_t2p_l31_c45a39a612_470.get()
                                                    _stmt_stack[-1].append(value_533)
                                                    value_534 = _Cell(value_533)
                                                    _stmt_stack[-1].append(value_534)
                                                    value_535 = local_t2p_l32_adacdc6612_475
                                                    value_536 = value_535 + 1.0
                                                    value_537 = _Cell(value_536)
                                                    _stmt_stack[-1].append(value_537)
                                                    value_538 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_534, value_537)
                                                    local_t2p_l32_adacdc6612_475 = value_538
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_532()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_478:
                                if value_478.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l38_1ba6fabe56_538 = _roots.bind(_Cell(value_478.value))
                                        with _roots.heap.statement_context:
                                            value_540 = None
                                            try:
                                                try:
                                                    def value_542():
                                                        nonlocal local_t2p_l32_adacdc6612_475
                                                        with _roots.heap.statement_context:
                                                            value_543 = local_t2p_l31_c45a39a612_470.get()
                                                            _stmt_stack[-1].append(value_543)
                                                            value_544 = _Cell(value_543)
                                                            _stmt_stack[-1].append(value_544)
                                                            value_545 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_544)
                                                    value_542()
                                                except _Thrown as value_541:
                                                    if value_541.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l39_f5e4bdac94_545 = _roots.bind(_Cell(value_541.value))
                                                    else:
                                                        raise
                                            except BaseException as value_541:
                                                value_540 = value_541
                                            if not isinstance(value_540, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_540):
                                                        pass
                                                except BaseException as value_541:
                                                    value_540 = value_541
                                            if value_540 is not None:
                                                raise value_540
                                        _stmt_stack.append([])
                                        try:
                                            value_547 = local_t2p_l38_1ba6fabe56_538.get()
                                            _stmt_stack[-1].append(value_547)
                                            raise _Thrown("_exception_1aae260824799b", value_547, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_478:
                            value_477 = value_478
                        if not isinstance(value_477, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_477):
                                    _stmt_stack.append([])
                                    try:
                                        value_548 = local_t2p_l31_c45a39a612_470.get()
                                        _stmt_stack[-1].append(value_548)
                                        value_549 = _Cell(value_548)
                                        _stmt_stack[-1].append(value_549)
                                        value_550 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_549)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_478:
                                value_477 = value_478
                        if value_477 is not None:
                            raise value_477
            _stmt_stack.append([])
            try:
                value_551 = local_t2p_l15_c11a0aeb31_47
                value_552 = _Cell(value_551)
                _stmt_stack[-1].append(value_552)
                value_553 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_552)
                _stmt_stack[-1].append(value_553)
                value_554 = _Cell(value_553)
                _stmt_stack[-1].append(value_554)
                value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_555)
                value_556 = _Cell(value_555)
                _stmt_stack[-1].append(value_556)
                with _roots.heap.scope_context:
                    try:
                        value_557 = _Vector([], 0)
                        local_t2p_l40_8779ef86a9_557 = _roots.bind(_Cell(value_557))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_559 = _roots.keep(local_t2p_l40_8779ef86a9_557)
                    value_560 = value_559
                value_561 = _Cell(value_560)
                _stmt_stack[-1].append(value_561)
                value_562 = _Cell("arm")
                _stmt_stack[-1].append(value_562)
                value_563 = _Cell(True)
                _stmt_stack[-1].append(value_563)
                value_564 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_554, value_556, value_561, value_562, value_563)
                _stmt_stack[-1].append(value_564)
            except (_Return, _Thrown) as _stmt_error:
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
                value_565 = _Cell("")
                _stmt_stack[-1].append(value_565)
                value_566 = _Cell(0.0)
                _stmt_stack[-1].append(value_566)
                value_567 = _Cell("")
                _stmt_stack[-1].append(value_567)
                value_568 = _Cell(False)
                _stmt_stack[-1].append(value_568)
                value_569 = _Cell(True)
                _stmt_stack[-1].append(value_569)
                value_570 = local_t2p_l5_b0cb50bf84_7.get()
                _stmt_stack[-1].append(value_570)
                value_571 = _Cell(value_570)
                _stmt_stack[-1].append(value_571)
                value_572 = local_t2p_l8_73d7c64049_19
                value_573 = _Cell(value_572)
                _stmt_stack[-1].append(value_573)
                value_574 = local_t2p_l9_48b1474cb7_23
                value_575 = _Cell(value_574)
                _stmt_stack[-1].append(value_575)
                value_576 = local_t2p_l11_3de17e38ad_31
                value_577 = _Cell(value_576)
                _stmt_stack[-1].append(value_577)
                value_578 = local_t2p_l12_ce5cecb714_35
                value_579 = _Cell(value_578)
                _stmt_stack[-1].append(value_579)
                value_580 = local_t2p_l19_4c1a73dcb3_63.get()
                _stmt_stack[-1].append(value_580)
                value_581 = _Cell(value_580)
                _stmt_stack[-1].append(value_581)
                value_582 = local_t2p_l20_414de710bd_67
                value_583 = _Cell(value_582)
                _stmt_stack[-1].append(value_583)
                def value_584(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7, argument8, argument9, argument10):
                        return fn_packages_client_web_src_window_drag_reca_fb2adf0bb7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                    def clone():
                        value_585 = capture0.get()
                        value_586 = _Cell(value_585)
                        value_587 = capture1.get()
                        value_588 = _Cell(value_587)
                        value_589 = capture2.get()
                        value_590 = _Cell(value_589)
                        value_591 = capture3.get()
                        value_592 = _Cell(value_591)
                        value_593 = capture4.get()
                        value_594 = _Cell(value_593)
                        value_595 = capture5.get()
                        value_596 = _Cell(value_595)
                        value_597 = capture6.get()
                        value_598 = _Cell(value_597)
                        return value_584(value_586, value_588, value_590, value_592, value_594, value_596, value_598)
                    return _Function(fn_packages_client_web_src_window_drag_reca_fb2adf0bb7, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_fb2adf0bb7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_599 = _roots.keep(value_584(value_571, value_573, value_575, value_577, value_579, value_581, value_583))
                value_600 = _Cell(value_599)
                _stmt_stack[-1].append(value_600)
                value_601 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_565, value_566, value_567, value_568, value_569, value_600)
                _stmt_stack[-1].append(value_601)
                raise _Return(value_601)
            except (_Return, _Thrown) as _stmt_error:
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
                value_602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_602)
                raise _Return(value_602)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_ac86c91a32 = False
def fn_packages_client_web_src_window_drag_reca_ac86c91a32(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_ac86c91a32"
    global _linked_fn_packages_client_web_src_window_drag_reca_ac86c91a32, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_ac86c91a32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_ac86c91a32 = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("rect")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l45_43479e4ff3_7 = value_7
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l45_43479e4ff3_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l44_98e87f3811_3.get()
                        local_t2p_l46_1d7e83e9bb_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l46_1d7e83e9bb_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "getBoundingClientRect"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l47_e24738c294_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l46_1d7e83e9bb_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l47_e24738c294_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l48_6e13c3f6c3_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l48_6e13c3f6c3_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l46_1d7e83e9bb_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l47_e24738c294_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = _Vector([], 0)
                            local_t2p_l49_dfa465f779_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l49_dfa465f779_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_27, value_29, value_31, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l45_43479e4ff3_7
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("x")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumberChecked_129609__963fdc70d1(state, value_47)
                        local_t2p_l50_a93244f920_48 = value_48
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l50_a93244f920_48
                    value_51 = value_50 == 0.0
                    if value_51:
                        value_52 = "0"
                    else:
                        value_53 = local_t2p_l50_a93244f920_48
                        value_54 = _roots.keep(_t2p_float_text(value_53, 64, "Decimal"))
                        value_52 = value_54
                    value_55 = _roots.keep(value_52)
                value_56 = "" + value_55
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l45_43479e4ff3_7
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("y")
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_60, value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumberChecked_129609__963fdc70d1(state, value_63)
                        local_t2p_l51_495981ac44_64 = value_64
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = local_t2p_l51_495981ac44_64
                    value_67 = value_66 == 0.0
                    if value_67:
                        value_68 = "0"
                    else:
                        value_69 = local_t2p_l51_495981ac44_64
                        value_70 = _roots.keep(_t2p_float_text(value_69, 64, "Decimal"))
                        value_68 = value_70
                    value_71 = _roots.keep(value_68)
                value_72 = "," + value_71
                value_73 = value_56 + value_72
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l45_43479e4ff3_7
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("width")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumberChecked_129609__963fdc70d1(state, value_80)
                        local_t2p_l52_4223434bf1_81 = value_81
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = local_t2p_l52_4223434bf1_81
                    value_84 = value_83 == 0.0
                    if value_84:
                        value_85 = "0"
                    else:
                        value_86 = local_t2p_l52_4223434bf1_81
                        value_87 = _roots.keep(_t2p_float_text(value_86, 64, "Decimal"))
                        value_85 = value_87
                    value_88 = _roots.keep(value_85)
                value_89 = "," + value_88
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l45_43479e4ff3_7
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("height")
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_93, value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumberChecked_129609__963fdc70d1(state, value_96)
                        local_t2p_l53_5fc9cb59f5_97 = value_97
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_99 = local_t2p_l53_5fc9cb59f5_97
                    value_100 = value_99 == 0.0
                    if value_100:
                        value_101 = "0"
                    else:
                        value_102 = local_t2p_l53_5fc9cb59f5_97
                        value_103 = _roots.keep(_t2p_float_text(value_102, 64, "Decimal"))
                        value_101 = value_103
                    value_104 = _roots.keep(value_101)
                value_105 = value_104 + ""
                value_106 = "," + value_105
                value_107 = value_89 + value_106
                value_108 = value_73 + value_107
                value_109 = value_108
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_109,))
                _stmt_stack[-1].append(value_110)
                _roots.operands[0].append(value_110)
                return value_110
            except (_Return, _Thrown) as _stmt_error:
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
                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_111)
                return value_111
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_0e85af6828 = False
def fn_packages_client_web_src_window_drag_reca_0e85af6828(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, local_t2p_l57_b6d032597d_3, local_t2p_l58_6c79e4146d_4):
    "Generated function: fn_packages_client_web_src_window_drag_reca_0e85af6828"
    global _linked_fn_packages_client_web_src_window_drag_reca_0e85af6828, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f09182f196e, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_0e85af6828:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_0e85af6828 = True
    with state._heap.frame(state, (local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, local_t2p_l57_b6d032597d_3, local_t2p_l58_6c79e4146d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("target")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l59_1390630493_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l57_b6d032597d_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("attributeName")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("RECALL_MARK")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("RECALL_MARK")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_14, value_20)
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = False
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        raise _Return(value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = _Vector([], 0)
                                local_t2p_l60_9f8a8b22eb_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = _roots.keep(local_t2p_l60_9f8a8b22eb_28)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l57_b6d032597d_3.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("addedNodes")
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_31, value_36)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_38 = _roots.keep(local_t2p_l60_9f8a8b22eb_28)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l57_b6d032597d_3.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("removedNodes")
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_41, value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_39, value_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_46 = _roots.keep(local_t2p_l60_9f8a8b22eb_28)
                            value_47 = value_46
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l61_2f58a2b6a6_51 = _roots.bind(_Cell(value_51))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_53 = local_t2p_l61_2f58a2b6a6_51.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(0.0)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_54, value_55)
                        local_t2p_l62_b3013a9588_56 = value_56
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_58 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_60 = local_t2p_l62_b3013a9588_56
                                            value_61 = value_60 >= 0.0
                                            value_62 = value_61
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_62:
                                            break
                                        try:
                                            def value_63():
                                                nonlocal local_t2p_l62_b3013a9588_56
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_64 = local_t2p_l61_2f58a2b6a6_51.get()
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = local_t2p_l62_b3013a9588_56
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_65, value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        local_t2p_l63_db453540ac_68 = value_68
                                                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_68)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_70 = local_t2p_l63_db453540ac_68
                                                                value_71 = _Cell(value_70)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = _Cell("Element")
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = _Cell(True)
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_72, value_73)
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = _Cell(value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_99045____bf6da7cd20(state, value_71, value_75)
                                                                value_77 = value_76
                                                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_77,))
                                                                _stmt_stack[-1].append(value_78)
                                                                local_t2p_l64_adcd6ff785_78 = value_78
                                                                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_78)
                                                            value_80 = local_t2p_l64_adcd6ff785_78
                                                            value_81 = _Cell(value_80)
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_81)
                                                            if value_82:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_84 = local_t2p_l63_db453540ac_68
                                                                                local_t2p_l65_f9c133897b_84 = value_84
                                                                                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_84)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_86 = local_t2p_l65_f9c133897b_84
                                                                                value_87 = _Cell(value_86)
                                                                                _stmt_stack[-1].append(value_87)
                                                                                value_88 = "matches"
                                                                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_88,))
                                                                                _stmt_stack[-1].append(value_89)
                                                                                value_90 = _Cell(value_89)
                                                                                _stmt_stack[-1].append(value_90)
                                                                                value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_87, value_90)
                                                                                _stmt_stack[-1].append(value_91)
                                                                                local_t2p_l66_5e235f308e_91 = value_91
                                                                                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_91)
                                                                            with _roots.heap.statement_context:
                                                                                value_93 = local_t2p_l65_f9c133897b_84
                                                                                value_94 = _Cell(value_93)
                                                                                _stmt_stack[-1].append(value_94)
                                                                                value_95 = local_t2p_l66_5e235f308e_91
                                                                                value_96 = _Cell(value_95)
                                                                                _stmt_stack[-1].append(value_96)
                                                                                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_94, value_96)
                                                                                _stmt_stack[-1].append(value_97)
                                                                                local_t2p_l67_c324e1f797_97 = value_97
                                                                                _roots.scopes[-1].append(local_t2p_l67_c324e1f797_97)
                                                                            value_99 = local_t2p_l67_c324e1f797_97
                                                                            value_100 = _Cell(value_99)
                                                                            _stmt_stack[-1].append(value_100)
                                                                            value_101 = local_t2p_l65_f9c133897b_84
                                                                            value_102 = _Cell(value_101)
                                                                            _stmt_stack[-1].append(value_102)
                                                                            value_103 = local_t2p_l66_5e235f308e_91
                                                                            value_104 = _Cell(value_103)
                                                                            _stmt_stack[-1].append(value_104)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_105 = state.global_packages_client_web_src_window_drag_reca_8f9ff36351.get()
                                                                                    _stmt_stack[-1].append(value_105)
                                                                                    value_106 = _Cell(value_105)
                                                                                    _stmt_stack[-1].append(value_106)
                                                                                    value_107 = _Cell("ROW_SELECTOR")
                                                                                    _stmt_stack[-1].append(value_107)
                                                                                    value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_106, value_107)
                                                                                    _stmt_stack[-1].append(value_108)
                                                                                    value_109 = _Cell(value_108)
                                                                                    _stmt_stack[-1].append(value_109)
                                                                                    value_110 = _roots.keep(_Vector([value_109], 1))
                                                                                    local_t2p_l68_7c1e8a52bd_110 = _roots.bind(_Cell(value_110))
                                                                                value_112 = _roots.keep(local_t2p_l68_7c1e8a52bd_110)
                                                                                value_113 = value_112
                                                                            value_114 = _Cell(value_113)
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_100, value_102, value_104, value_114)
                                                                            _stmt_stack[-1].append(value_115)
                                                                            value_116 = value_115
                                                                        local_t2p_l69_b7c6e616fa_116 = value_116
                                                                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_116)
                                                                    value_118 = local_t2p_l69_b7c6e616fa_116
                                                                    value_119 = _Cell(value_118)
                                                                    _stmt_stack[-1].append(value_119)
                                                                    value_120 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_119)
                                                                    if value_120:
                                                                        value_122 = local_t2p_l69_b7c6e616fa_116
                                                                        value_121 = value_122
                                                                    else:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_123 = local_t2p_l63_db453540ac_68
                                                                                local_t2p_l70_df915044d4_123 = value_123
                                                                                _roots.scopes[-1].append(local_t2p_l70_df915044d4_123)
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_125 = local_t2p_l70_df915044d4_123
                                                                                value_126 = _Cell(value_125)
                                                                                _stmt_stack[-1].append(value_126)
                                                                                value_127 = "querySelector"
                                                                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_127,))
                                                                                _stmt_stack[-1].append(value_128)
                                                                                value_129 = _Cell(value_128)
                                                                                _stmt_stack[-1].append(value_129)
                                                                                value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_126, value_129)
                                                                                _stmt_stack[-1].append(value_130)
                                                                                local_t2p_l71_410ee583b3_130 = value_130
                                                                                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_130)
                                                                            with _roots.heap.statement_context:
                                                                                value_132 = local_t2p_l70_df915044d4_123
                                                                                value_133 = _Cell(value_132)
                                                                                _stmt_stack[-1].append(value_133)
                                                                                value_134 = local_t2p_l71_410ee583b3_130
                                                                                value_135 = _Cell(value_134)
                                                                                _stmt_stack[-1].append(value_135)
                                                                                value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_133, value_135)
                                                                                _stmt_stack[-1].append(value_136)
                                                                                local_t2p_l72_8a8b358134_136 = value_136
                                                                                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_136)
                                                                            value_138 = local_t2p_l72_8a8b358134_136
                                                                            value_139 = _Cell(value_138)
                                                                            _stmt_stack[-1].append(value_139)
                                                                            value_140 = local_t2p_l70_df915044d4_123
                                                                            value_141 = _Cell(value_140)
                                                                            _stmt_stack[-1].append(value_141)
                                                                            value_142 = local_t2p_l71_410ee583b3_130
                                                                            value_143 = _Cell(value_142)
                                                                            _stmt_stack[-1].append(value_143)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_144 = state.global_packages_client_web_src_window_drag_reca_8f9ff36351.get()
                                                                                    _stmt_stack[-1].append(value_144)
                                                                                    value_145 = _Cell(value_144)
                                                                                    _stmt_stack[-1].append(value_145)
                                                                                    value_146 = _Cell("ROW_SELECTOR")
                                                                                    _stmt_stack[-1].append(value_146)
                                                                                    value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_145, value_146)
                                                                                    _stmt_stack[-1].append(value_147)
                                                                                    value_148 = _Cell(value_147)
                                                                                    _stmt_stack[-1].append(value_148)
                                                                                    value_149 = _roots.keep(_Vector([value_148], 1))
                                                                                    local_t2p_l73_0c46b7f83c_149 = _roots.bind(_Cell(value_149))
                                                                                value_151 = _roots.keep(local_t2p_l73_0c46b7f83c_149)
                                                                                value_152 = value_151
                                                                            value_153 = _Cell(value_152)
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_139, value_141, value_143, value_153)
                                                                            _stmt_stack[-1].append(value_154)
                                                                            value_155 = value_154
                                                                        value_156 = _Cell(value_155)
                                                                        _stmt_stack[-1].append(value_156)
                                                                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                                                                        _stmt_stack[-1].append(value_157)
                                                                        value_158 = _Cell(value_157)
                                                                        _stmt_stack[-1].append(value_158)
                                                                        value_159 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_156, value_158)
                                                                        value_160 = not (value_159)
                                                                        value_161 = value_160
                                                                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_161,))
                                                                        _stmt_stack[-1].append(value_162)
                                                                        value_121 = value_162
                                                                    value_163 = _roots.keep(value_121)
                                                                value_83 = value_163
                                                            else:
                                                                value_164 = local_t2p_l64_adcd6ff785_78
                                                                value_83 = value_164
                                                            value_165 = _roots.keep(value_83)
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_166)
                                                        if value_167:
                                                            with _roots.heap.statement_context:
                                                                value_168 = True
                                                                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_168,))
                                                                _stmt_stack[-1].append(value_169)
                                                                raise _Return(value_169)
                                                        else:
                                                            pass
                                            value_63()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_170():
                                                nonlocal local_t2p_l62_b3013a9588_56
                                                _stmt_stack.append([])
                                                try:
                                                    value_171 = local_t2p_l61_2f58a2b6a6_51.get()
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = local_t2p_l62_b3013a9588_56
                                                    value_174 = value_173 + 1.0
                                                    value_175 = _Cell(value_174)
                                                    _stmt_stack[-1].append(value_175)
                                                    value_176 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_172, value_175)
                                                    local_t2p_l62_b3013a9588_56 = value_176
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_170()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_59:
                                if value_59.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l74_dfd2936577_176 = _roots.bind(_Cell(value_59.value))
                                        with _roots.heap.statement_context:
                                            value_178 = None
                                            try:
                                                try:
                                                    def value_180():
                                                        nonlocal local_t2p_l62_b3013a9588_56
                                                        with _roots.heap.statement_context:
                                                            value_181 = local_t2p_l61_2f58a2b6a6_51.get()
                                                            _stmt_stack[-1].append(value_181)
                                                            value_182 = _Cell(value_181)
                                                            _stmt_stack[-1].append(value_182)
                                                            value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_182)
                                                    value_180()
                                                except _Thrown as value_179:
                                                    if value_179.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l75_8904cfc5f1_183 = _roots.bind(_Cell(value_179.value))
                                                    else:
                                                        raise
                                            except BaseException as value_179:
                                                value_178 = value_179
                                            if not isinstance(value_178, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_178):
                                                        pass
                                                except BaseException as value_179:
                                                    value_178 = value_179
                                            if value_178 is not None:
                                                raise value_178
                                        _stmt_stack.append([])
                                        try:
                                            value_185 = local_t2p_l74_dfd2936577_176.get()
                                            _stmt_stack[-1].append(value_185)
                                            raise _Thrown("_exception_1aae260824799b", value_185, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_59:
                            value_58 = value_59
                        if not isinstance(value_58, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_58):
                                    _stmt_stack.append([])
                                    try:
                                        value_186 = local_t2p_l61_2f58a2b6a6_51.get()
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_187)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_59:
                                value_58 = value_59
                        if value_58 is not None:
                            raise value_58
            _stmt_stack.append([])
            try:
                value_189 = local_t2p_l59_1390630493_8.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = local_t2p_l57_b6d032597d_3.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("target")
                _stmt_stack[-1].append(value_193)
                value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_192, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("Element")
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(True)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_196, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_99045____bf6da7cd20(state, value_195, value_199)
                value_201 = value_200
                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_201,))
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_203)
                if value_204:
                    value_206 = local_t2p_l57_b6d032597d_3.get()
                    _stmt_stack[-1].append(value_206)
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = _Cell("target")
                    _stmt_stack[-1].append(value_208)
                    value_209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_207, value_208)
                    _stmt_stack[-1].append(value_209)
                    value_205 = value_209
                else:
                    value_210 = local_t2p_l57_b6d032597d_3.get()
                    _stmt_stack[-1].append(value_210)
                    value_211 = _Cell(value_210)
                    _stmt_stack[-1].append(value_211)
                    value_212 = _Cell("target")
                    _stmt_stack[-1].append(value_212)
                    value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_211, value_212)
                    _stmt_stack[-1].append(value_213)
                    value_214 = _Cell(value_213)
                    _stmt_stack[-1].append(value_214)
                    value_215 = _Cell("parentElement")
                    _stmt_stack[-1].append(value_215)
                    value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_214, value_215)
                    _stmt_stack[-1].append(value_216)
                    value_205 = value_216
                value_217 = _Cell(value_205)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_190, value_217)
            except (_Return, _Thrown) as _stmt_error:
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
                value_219 = local_t2p_l59_1390630493_8.get()
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_222, value_224)
                value_226 = value_225
                value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_226,))
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_228)
                if value_229:
                    _stmt_stack.append([])
                    try:
                        value_230 = False
                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_230,))
                        _stmt_stack[-1].append(value_231)
                        raise _Return(value_231)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_232 = local_t2p_l57_b6d032597d_3.get()
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell("type")
                _stmt_stack[-1].append(value_234)
                value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_233, value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = "childList"
                value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_237,))
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_236, value_239)
                value_241 = value_240
                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_241,))
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_243)
                if value_244:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_245 = local_t2p_l58_6c79e4146d_4.get()
                                _stmt_stack[-1].append(value_245)
                                value_246 = _Cell(value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_246)
                                _stmt_stack[-1].append(value_247)
                                local_t2p_l76_7abea40ec6_247 = _roots.bind(_Cell(value_247))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_249 = local_t2p_l76_7abea40ec6_247.get()
                                _stmt_stack[-1].append(value_249)
                                value_250 = _Cell(value_249)
                                _stmt_stack[-1].append(value_250)
                                value_251 = _Cell(0.0)
                                _stmt_stack[-1].append(value_251)
                                value_252 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_250, value_251)
                                local_t2p_l77_93acd82ba8_252 = value_252
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_254 = None
                                try:
                                    try:
                                        def value_256():
                                            nonlocal local_t2p_l77_93acd82ba8_252
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_257 = local_t2p_l77_93acd82ba8_252
                                                        value_258 = value_257 >= 0.0
                                                        value_259 = value_258
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_259:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_260 = local_t2p_l76_7abea40ec6_247.get()
                                                                _stmt_stack[-1].append(value_260)
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = local_t2p_l77_93acd82ba8_252
                                                                value_263 = _Cell(value_262)
                                                                _stmt_stack[-1].append(value_263)
                                                                value_264 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_261, value_263)
                                                                _stmt_stack[-1].append(value_264)
                                                                local_t2p_l78_74f2c69a00_264 = value_264
                                                                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_264)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_266 = local_t2p_l59_1390630493_8.get()
                                                                        _stmt_stack[-1].append(value_266)
                                                                        value_267 = _Cell(value_266)
                                                                        _stmt_stack[-1].append(value_267)
                                                                        value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267)
                                                                        _stmt_stack[-1].append(value_268)
                                                                        local_t2p_l79_e582939d8a_268 = value_268
                                                                        _roots.scopes[-1].append(local_t2p_l79_e582939d8a_268)
                                                                    with _roots.heap.statement_context:
                                                                        value_270 = local_t2p_l79_e582939d8a_268
                                                                        value_271 = _Cell(value_270)
                                                                        _stmt_stack[-1].append(value_271)
                                                                        value_272 = "contains"
                                                                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_272,))
                                                                        _stmt_stack[-1].append(value_273)
                                                                        value_274 = _Cell(value_273)
                                                                        _stmt_stack[-1].append(value_274)
                                                                        value_275 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_271, value_274)
                                                                        _stmt_stack[-1].append(value_275)
                                                                        local_t2p_l80_57d75c6e32_275 = value_275
                                                                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_275)
                                                                    with _roots.heap.statement_context:
                                                                        value_277 = local_t2p_l79_e582939d8a_268
                                                                        value_278 = _Cell(value_277)
                                                                        _stmt_stack[-1].append(value_278)
                                                                        value_279 = local_t2p_l80_57d75c6e32_275
                                                                        value_280 = _Cell(value_279)
                                                                        _stmt_stack[-1].append(value_280)
                                                                        value_281 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_278, value_280)
                                                                        _stmt_stack[-1].append(value_281)
                                                                        local_t2p_l81_ac80d6242e_281 = value_281
                                                                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_281)
                                                                    value_283 = local_t2p_l81_ac80d6242e_281
                                                                    value_284 = _Cell(value_283)
                                                                    _stmt_stack[-1].append(value_284)
                                                                    value_285 = local_t2p_l79_e582939d8a_268
                                                                    value_286 = _Cell(value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = local_t2p_l80_57d75c6e32_275
                                                                    value_288 = _Cell(value_287)
                                                                    _stmt_stack[-1].append(value_288)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_289 = local_t2p_l78_74f2c69a00_264
                                                                            value_290 = _Cell(value_289)
                                                                            value_291 = _Vector([value_290], 1)
                                                                            local_t2p_l82_620cd159b2_291 = _roots.bind(_Cell(value_291))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_293 = _roots.keep(local_t2p_l82_620cd159b2_291)
                                                                        value_294 = value_293
                                                                    value_295 = _Cell(value_294)
                                                                    _stmt_stack[-1].append(value_295)
                                                                    value_296 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_284, value_286, value_288, value_295)
                                                                    _stmt_stack[-1].append(value_296)
                                                                    value_297 = value_296
                                                                value_298 = _Cell(value_297)
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_298)
                                                                if value_299:
                                                                    with _roots.heap.statement_context:
                                                                        value_300 = True
                                                                        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_300,))
                                                                        _stmt_stack[-1].append(value_301)
                                                                        raise _Return(value_301)
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_302 = local_t2p_l76_7abea40ec6_247.get()
                                                            _stmt_stack[-1].append(value_302)
                                                            value_303 = _Cell(value_302)
                                                            _stmt_stack[-1].append(value_303)
                                                            value_304 = local_t2p_l77_93acd82ba8_252
                                                            value_305 = value_304 + 1.0
                                                            value_306 = _Cell(value_305)
                                                            _stmt_stack[-1].append(value_306)
                                                            value_307 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_303, value_306)
                                                            local_t2p_l77_93acd82ba8_252 = value_307
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_256()
                                    except _Thrown as value_255:
                                        if value_255.type_key == "_exception_1aae260824799b":
                                            with _roots.heap.scope_context:
                                                local_t2p_l83_8862fa430a_307 = _roots.bind(_Cell(value_255.value))
                                                with _roots.heap.statement_context:
                                                    value_309 = None
                                                    try:
                                                        try:
                                                            def value_311():
                                                                nonlocal local_t2p_l77_93acd82ba8_252
                                                                with _roots.heap.statement_context:
                                                                    value_312 = local_t2p_l76_7abea40ec6_247.get()
                                                                    _stmt_stack[-1].append(value_312)
                                                                    value_313 = _Cell(value_312)
                                                                    _stmt_stack[-1].append(value_313)
                                                                    value_314 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_313)
                                                            value_311()
                                                        except _Thrown as value_310:
                                                            if value_310.type_key == "_exception_1aae260824799b":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l84_b80febd6a6_314 = _roots.bind(_Cell(value_310.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_310:
                                                        value_309 = value_310
                                                    if not isinstance(value_309, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_309):
                                                                pass
                                                        except BaseException as value_310:
                                                            value_309 = value_310
                                                    if value_309 is not None:
                                                        raise value_309
                                                _stmt_stack.append([])
                                                try:
                                                    value_316 = local_t2p_l83_8862fa430a_307.get()
                                                    _stmt_stack[-1].append(value_316)
                                                    raise _Thrown("_exception_1aae260824799b", value_316, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_255:
                                    value_254 = value_255
                                if not isinstance(value_254, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_254):
                                            def value_317():
                                                nonlocal local_t2p_l77_93acd82ba8_252
                                                _stmt_stack.append([])
                                                try:
                                                    value_318 = local_t2p_l76_7abea40ec6_247.get()
                                                    _stmt_stack[-1].append(value_318)
                                                    value_319 = _Cell(value_318)
                                                    _stmt_stack[-1].append(value_319)
                                                    value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_319)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_317()
                                    except BaseException as value_255:
                                        value_254 = value_255
                                if value_254 is not None:
                                    raise value_254
                    _stmt_stack.append([])
                    try:
                        value_321 = False
                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_321,))
                        _stmt_stack[-1].append(value_322)
                        raise _Return(value_322)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_323 = local_t2p_l59_1390630493_8.get()
                                _stmt_stack[-1].append(value_323)
                                value_324 = _Cell(value_323)
                                _stmt_stack[-1].append(value_324)
                                value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324)
                                _stmt_stack[-1].append(value_325)
                                local_t2p_l85_d19e62c43f_325 = value_325
                                _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_325)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_327 = local_t2p_l85_d19e62c43f_325
                                value_328 = _Cell(value_327)
                                _stmt_stack[-1].append(value_328)
                                value_329 = "closest"
                                value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_329,))
                                _stmt_stack[-1].append(value_330)
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                value_332 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_328, value_331)
                                _stmt_stack[-1].append(value_332)
                                local_t2p_l86_e42fdd540d_332 = value_332
                                _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_332)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_334 = local_t2p_l85_d19e62c43f_325
                                value_335 = _Cell(value_334)
                                _stmt_stack[-1].append(value_335)
                                value_336 = local_t2p_l86_e42fdd540d_332
                                value_337 = _Cell(value_336)
                                _stmt_stack[-1].append(value_337)
                                value_338 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_335, value_337)
                                _stmt_stack[-1].append(value_338)
                                local_t2p_l87_b8501ed3b0_338 = value_338
                                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_338)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_340 = local_t2p_l87_b8501ed3b0_338
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = local_t2p_l85_d19e62c43f_325
                            value_343 = _Cell(value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = local_t2p_l86_e42fdd540d_332
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_346 = state.global_packages_client_web_src_window_drag_reca_8f9ff36351.get()
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = _Cell("ROW_SELECTOR")
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_347, value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = _Cell(value_349)
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = _roots.keep(_Vector([value_350], 1))
                                    local_t2p_l88_53a4f681e3_351 = _roots.bind(_Cell(value_351))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_353 = _roots.keep(local_t2p_l88_53a4f681e3_351)
                                value_354 = value_353
                            value_355 = _Cell(value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_341, value_343, value_345, value_355)
                            _stmt_stack[-1].append(value_356)
                            value_357 = value_356
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        value_361 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_358, value_360)
                        value_362 = not (value_361)
                        value_363 = value_362
                        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_363,))
                        _stmt_stack[-1].append(value_364)
                        local_t2p_l89_8ab40717a2_364 = value_364
                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_364)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_366 = local_t2p_l89_8ab40717a2_364
                    value_367 = _Cell(value_366)
                    _stmt_stack[-1].append(value_367)
                    value_368 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_367)
                    if value_368:
                        value_370 = local_t2p_l89_8ab40717a2_364
                        value_369 = value_370
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_371 = local_t2p_l59_1390630493_8.get()
                                _stmt_stack[-1].append(value_371)
                                value_372 = _Cell(value_371)
                                _stmt_stack[-1].append(value_372)
                                value_373 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_372)
                                _stmt_stack[-1].append(value_373)
                                local_t2p_l90_7eadb0def4_373 = value_373
                                _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_373)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_375 = local_t2p_l90_7eadb0def4_373
                                value_376 = _Cell(value_375)
                                _stmt_stack[-1].append(value_376)
                                value_377 = "querySelector"
                                value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_377,))
                                _stmt_stack[-1].append(value_378)
                                value_379 = _Cell(value_378)
                                _stmt_stack[-1].append(value_379)
                                value_380 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_376, value_379)
                                _stmt_stack[-1].append(value_380)
                                local_t2p_l91_73f9084c56_380 = value_380
                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_380)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_382 = local_t2p_l90_7eadb0def4_373
                                value_383 = _Cell(value_382)
                                _stmt_stack[-1].append(value_383)
                                value_384 = local_t2p_l91_73f9084c56_380
                                value_385 = _Cell(value_384)
                                _stmt_stack[-1].append(value_385)
                                value_386 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_383, value_385)
                                _stmt_stack[-1].append(value_386)
                                local_t2p_l92_887e886a3b_386 = value_386
                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_386)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_388 = local_t2p_l92_887e886a3b_386
                            value_389 = _Cell(value_388)
                            _stmt_stack[-1].append(value_389)
                            value_390 = local_t2p_l90_7eadb0def4_373
                            value_391 = _Cell(value_390)
                            _stmt_stack[-1].append(value_391)
                            value_392 = local_t2p_l91_73f9084c56_380
                            value_393 = _Cell(value_392)
                            _stmt_stack[-1].append(value_393)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_394 = state.global_packages_client_web_src_window_drag_reca_8f9ff36351.get()
                                    _stmt_stack[-1].append(value_394)
                                    value_395 = _Cell(value_394)
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = _Cell("ROW_SELECTOR")
                                    _stmt_stack[-1].append(value_396)
                                    value_397 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_395, value_396)
                                    _stmt_stack[-1].append(value_397)
                                    value_398 = _Cell(value_397)
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = _roots.keep(_Vector([value_398], 1))
                                    local_t2p_l93_bae8f70828_399 = _roots.bind(_Cell(value_399))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_401 = _roots.keep(local_t2p_l93_bae8f70828_399)
                                value_402 = value_401
                            value_403 = _Cell(value_402)
                            _stmt_stack[-1].append(value_403)
                            value_404 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_389, value_391, value_393, value_403)
                            _stmt_stack[-1].append(value_404)
                            value_405 = value_404
                        value_406 = _Cell(value_405)
                        _stmt_stack[-1].append(value_406)
                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_406, value_408)
                        value_410 = not (value_409)
                        value_411 = value_410
                        value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_411,))
                        _stmt_stack[-1].append(value_412)
                        value_369 = value_412
                    value_413 = _roots.keep(value_369)
                raise _Return(value_413)
            except (_Return, _Thrown) as _stmt_error:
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
                value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_414)
                raise _Return(value_414)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_aa8f47a106 = False
def fn_packages_client_web_src_window_drag_reca_aa8f47a106(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_aa8f47a106"
    global _linked_fn_packages_client_web_src_window_drag_reca_aa8f47a106, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_aa8f47a106:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_aa8f47a106 = True
    with state._heap.frame(state, (local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("handle")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l98_fb80d8a83a_7 = value_7
                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l98_fb80d8a83a_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("requestAnimationFrame")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    try:
                        value_17 = local_t2p_l97_710aa6b62f_3.get()
                        value_18 = _Cell(value_17)
                        value_19 = _Vector([value_18], 1)
                        local_t2p_l99_92f082e013_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l99_92f082e013_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("requestAnimationFrame")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_14, value_16, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = _Cell("")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(0.0)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l98_fb80d8a83a_7
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_packages_client_web_src_window_drag_reca_73dcfe643c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _Cell(value_37)
                        return value_36(value_38)
                    return _Function(fn_packages_client_web_src_window_drag_reca_73dcfe643c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_73dcfe643c), (state, capture0,))
                value_39 = _roots.keep(value_36(value_35))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_29, value_30, value_31, value_32, value_33, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_b46e5c99e6 = False
def fn_packages_client_web_src_window_drag_reca_b46e5c99e6(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3, local_t2p_l104_7e36effbcb_4):
    "Generated function: fn_packages_client_web_src_window_drag_reca_b46e5c99e6"
    global _linked_fn_packages_client_web_src_window_drag_reca_b46e5c99e6, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_b46e5c99e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_b46e5c99e6 = True
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3, local_t2p_l104_7e36effbcb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("observer")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l105_94afa48e74_8 = value_8
                _roots.scopes[-1].append(local_t2p_l105_94afa48e74_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_10, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = "function"
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_15, value_18)
                value_20 = not (value_19)
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(0.0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(True)
                        _stmt_stack[-1].append(value_29)
                        def value_30():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_packages_client_web_src_window_drag_reca_095833adb7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_30()
                            return _Function(fn_packages_client_web_src_window_drag_reca_095833adb7, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_095833adb7), (state, ))
                        value_31 = _roots.keep(value_30())
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_25, value_26, value_27, value_28, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
                    except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l105_94afa48e74_8
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = local_t2p_l104_7e36effbcb_4.get()
                        value_41 = _Cell(value_40)
                        value_42 = _Vector([value_41], 1)
                        local_t2p_l106_ce297db04e_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l106_ce297db04e_42)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_39, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_48)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_50 = local_t2p_l105_94afa48e74_8
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l107_4e12ac27c8_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l107_4e12ac27c8_52
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = "observe"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_55, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l108_d9cd7b3475_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_59)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_61 = local_t2p_l107_4e12ac27c8_52
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l108_d9cd7b3475_59
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_62, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l109_9cb708f1bd_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = local_t2p_l109_9cb708f1bd_65
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l107_4e12ac27c8_52
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l108_d9cd7b3475_59
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    with _roots.heap.scope_context:
                        try:
                            value_73 = local_t2p_l103_c6600a5705_3.get()
                            value_74 = _Cell(value_73)
                            value_75 = _Vector([value_74], 1)
                            local_t2p_l110_ea352cdc7a_75 = _roots.bind(_Cell(value_75))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_77 = _roots.keep(local_t2p_l110_ea352cdc7a_75)
                        value_78 = value_77
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_68, value_70, value_72, value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = value_80
            except (_Return, _Thrown) as _stmt_error:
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
                value_82 = _Cell("")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(0.0)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(False)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l105_94afa48e74_8
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                def value_89(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_packages_client_web_src_window_drag_reca_3abf869e7f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_90 = capture0.get()
                        value_91 = _Cell(value_90)
                        return value_89(value_91)
                    return _Function(fn_packages_client_web_src_window_drag_reca_3abf869e7f, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_3abf869e7f), (state, capture0,))
                value_92 = _roots.keep(value_89(value_88))
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_82, value_83, value_84, value_85, value_86, value_93)
                _stmt_stack[-1].append(value_94)
                _roots.operands[0].append(value_94)
                return value_94
            except (_Return, _Thrown) as _stmt_error:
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
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_95)
                return value_95
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_dadd93e29c = False
def fn_packages_client_web_src_window_drag_reca_dadd93e29c(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_reca_dadd93e29c"
    global _linked_fn_packages_client_web_src_window_drag_reca_dadd93e29c, unit_5f09182f196e, unit_5f1acd6a945c, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_dadd93e29c:
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_dadd93e29c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_window_drag_reca_8f9ff36351.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("DRAG_MARK")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("DRAG_MARK")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_8)
                value_10 = value_9 + "]"
                value_11 = "[" + value_10
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = state.global_packages_client_web_src_window_drag_reca_16dea51123.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = 2.0
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = state.global_packages_client_web_src_window_drag_reca_2bcffdbe4e.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = "transitionstart"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = "transitionend"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_27,))
                        value_29 = _Cell(value_28)
                        value_30 = "animationstart"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_30,))
                        value_32 = _Cell(value_31)
                        value_33 = "animationend"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_33,))
                        value_35 = _Cell(value_34)
                        value_36 = _Vector([value_26, value_29, value_32, value_35], 4)
                        local_t2p_l111_90fcc95819_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l111_90fcc95819_36)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_42)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_7299ff61d2 = False
def fn_packages_client_web_src_window_drag_reca_7299ff61d2(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_7299ff61d2"
    global _linked_fn_packages_client_web_src_window_drag_reca_7299ff61d2, unit_5f09182f196e
    if not _linked_fn_packages_client_web_src_window_drag_reca_7299ff61d2:
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        _linked_fn_packages_client_web_src_window_drag_reca_7299ff61d2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l112_d2555c70f0_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l112_d2555c70f0_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_dfd0d64fe3 = False
def fn_packages_client_web_src_window_drag_reca_dfd0d64fe3(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_reca_dfd0d64fe3"
    global _linked_fn_packages_client_web_src_window_drag_reca_dfd0d64fe3, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_dfd0d64fe3:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_dfd0d64fe3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.get()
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
                value_4 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.get()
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
                value_7 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.get()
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

_linked_fn_packages_client_web_src_window_drag_reca_92977b8591 = False
def fn_packages_client_web_src_window_drag_reca_92977b8591(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_92977b8591"
    global _linked_fn_packages_client_web_src_window_drag_reca_92977b8591, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_window_drag_reca_92977b8591:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_window_drag_reca_92977b8591 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("installWindowDragRecall")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("installWindowDragRecall_3172")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_reca_043540c8af(state)
                    def clone():
                        return value_5()
                    return _Function(fn_packages_client_web_src_window_drag_reca_043540c8af, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_043540c8af), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l113_2af19f2002_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l113_2af19f2002_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_a0963dd5e9 = False
def fn_packages_client_web_src_window_drag_reca_a0963dd5e9(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_a0963dd5e9"
    global _linked_fn_packages_client_web_src_window_drag_reca_a0963dd5e9, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_window_drag_reca_a0963dd5e9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_window_drag_reca_a0963dd5e9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("DRAG_MARK")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("./regions.ts")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_reca_e6a142e165(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_web_src_window_drag_reca_e6a142e165, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_e6a142e165), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("RECALL_MARK")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./regions.ts")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_reca_e6a142e165(state)
                    def clone():
                        return value_10()
                    return _Function(fn_packages_client_web_src_window_drag_reca_e6a142e165, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_e6a142e165), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _roots.keep(_Vector([value_7, value_14], 2))
                local_t2p_l114_c1b047f1d0_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l114_c1b047f1d0_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_e6a142e165 = False
def fn_packages_client_web_src_window_drag_reca_e6a142e165(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_e6a142e165"
    global _linked_fn_packages_client_web_src_window_drag_reca_e6a142e165, unit_5f09182f196e
    if not _linked_fn_packages_client_web_src_window_drag_reca_e6a142e165:
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        _linked_fn_packages_client_web_src_window_drag_reca_e6a142e165 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_window_drag_reca_3934a0ddea = False
def fn_packages_client_web_src_window_drag_reca_3934a0ddea(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l117_eddef7ff3e_2):
    "Generated function: fn_packages_client_web_src_window_drag_reca_3934a0ddea"
    global _linked_fn_packages_client_web_src_window_drag_reca_3934a0ddea, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_3934a0ddea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_3934a0ddea = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l117_eddef7ff3e_2, _leaf_result))

def fn_packages_client_web_src_window_drag_reca_b7827cd4fe(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_b7827cd4fe"
    with state._heap.frame(state, (local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l121_e79894b9e9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l118_0f6ac37989_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l119_ee62bc8e3f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_packages_client_web_src_window_drag_reca_3934a0ddea(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_82f38c6813 = False
def fn_packages_client_web_src_window_drag_reca_82f38c6813(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_82f38c6813"
    global _linked_fn_packages_client_web_src_window_drag_reca_82f38c6813, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_82f38c6813:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_82f38c6813 = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, local_t2p_l125_dfc203f750_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l123_b768544202_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l125_dfc203f750_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l125_dfc203f750_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_packages_client_web_src_window_drag_reca_aa8f47a106(state, value_6, value_8, value_10, value_15)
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

_linked_fn_packages_client_web_src_window_drag_reca_01078f1a5d = False
def fn_packages_client_web_src_window_drag_reca_01078f1a5d(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_01078f1a5d"
    global _linked_fn_packages_client_web_src_window_drag_reca_01078f1a5d, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_01078f1a5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_01078f1a5d = True
    with state._heap.frame(state, (local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l127_ca7e0756c7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l129_56603719a4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l126_a538c967b7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l129_56603719a4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l129_56603719a4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_packages_client_web_src_window_drag_reca_b46e5c99e6(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_22e7a3dff5 = False
def fn_packages_client_web_src_window_drag_reca_22e7a3dff5(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_22e7a3dff5"
    global _linked_fn_packages_client_web_src_window_drag_reca_22e7a3dff5, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_22e7a3dff5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_22e7a3dff5 = True
    with state._heap.frame(state, (local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l131_8161343142_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l133_93c8fd8dd5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l130_57da4bd172_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l133_93c8fd8dd5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_packages_client_web_src_window_drag_reca_ac86c91a32(state, value_6, value_8, value_10, value_15)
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

_linked_fn_packages_client_web_src_window_drag_reca_30a268546b = False
def fn_packages_client_web_src_window_drag_reca_30a268546b(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_30a268546b"
    global _linked_fn_packages_client_web_src_window_drag_reca_30a268546b, unit_73e301235121, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_30a268546b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_30a268546b = True
    with state._heap.frame(state, (local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, local_t2p_l137_81d478ef98_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l137_81d478ef98_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("packages_client_web_src_window_drag_recall_ts:7306")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("readBox")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(1.0)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("")
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(True)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(True)
                        _stmt_stack[-1].append(value_12)
                        def value_13():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_packages_client_web_src_window_drag_reca_22e7a3dff5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_13()
                            return _Function(fn_packages_client_web_src_window_drag_reca_22e7a3dff5, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_22e7a3dff5), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        with _roots.heap.scope_context:
                            try:
                                value_20 = local_t2p_l137_81d478ef98_3.get()
                                value_21 = _Cell(value_20)
                                value_22 = _Vector([value_21], 1)
                                local_t2p_l138_ca7e7b6362_22 = _roots.bind(_Cell(value_22))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = _roots.keep(local_t2p_l138_ca7e7b6362_22)
                            value_25 = value_24
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("readBox")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_17, value_19, value_26, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _roots.keep(_Vector([value_6, value_30], 2))
                        local_t2p_l139_5521bc3a57_31 = _roots.bind(_Cell(value_31))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l139_5521bc3a57_31)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_54d6a42e1c = False
def fn_packages_client_web_src_window_drag_reca_54d6a42e1c(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_54d6a42e1c"
    global _linked_fn_packages_client_web_src_window_drag_reca_54d6a42e1c, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_54d6a42e1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_54d6a42e1c = True
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l143_6d81c35155_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l141_870182163f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l143_6d81c35155_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_packages_client_web_src_window_drag_reca_30a268546b(state, value_6, value_8, value_10, value_15)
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

_linked_fn_packages_client_web_src_window_drag_reca_abcf5c7828 = False
def fn_packages_client_web_src_window_drag_reca_abcf5c7828(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2, local_t2p_l147_f90dc91665_3, local_t2p_l148_6d4368a803_4, local_t2p_l149_a3697c3e83_5):
    "Generated function: fn_packages_client_web_src_window_drag_reca_abcf5c7828"
    global _linked_fn_packages_client_web_src_window_drag_reca_abcf5c7828, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_window_drag_reca_abcf5c7828:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_window_drag_reca_abcf5c7828 = True
    with state._heap.frame(state, (local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, local_t2p_l146_e0c98ecf34_2, local_t2p_l147_f90dc91665_3, local_t2p_l148_6d4368a803_4, local_t2p_l149_a3697c3e83_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l144_afba9a0f90_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l150_e87f8ce08f_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = local_t2p_l150_e87f8ce08f_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "get"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l151_9fc4f6207a_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l150_e87f8ce08f_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l151_9fc4f6207a_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l152_3241db987f_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l152_3241db987f_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l150_e87f8ce08f_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l151_9fc4f6207a_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l149_a3697c3e83_5.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l153_32630c5be0_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l153_32630c5be0_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l145_0cd52f4c23_1.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l154_d6377fcd0c_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_42)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_44 = local_t2p_l154_d6377fcd0c_42
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = "get"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_46,))
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_45, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l155_a896252f35_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_49)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_51 = local_t2p_l154_d6377fcd0c_42
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l155_a896252f35_49
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_52, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l156_cfe87aebb9_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = local_t2p_l156_cfe87aebb9_55
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l154_d6377fcd0c_42
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = local_t2p_l155_a896252f35_49
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    with _roots.heap.scope_context:
                        try:
                            value_63 = local_t2p_l149_a3697c3e83_5.get()
                            value_64 = _Cell(value_63)
                            value_65 = _Vector([value_64], 1)
                            local_t2p_l157_50fb04dc1b_65 = _roots.bind(_Cell(value_65))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_67 = _roots.keep(local_t2p_l157_50fb04dc1b_65)
                        value_68 = value_67
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_58, value_60, value_62, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = value_70
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_39, value_72)
                value_74 = not (value_73)
                value_75 = value_74
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_75,))
                _stmt_stack[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_83ce7dca9c = False
def fn_packages_client_web_src_window_drag_reca_83ce7dca9c(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3, local_t2p_l162_8080691cd2_4, local_t2p_l163_2b47db7f96_5):
    "Generated function: fn_packages_client_web_src_window_drag_reca_83ce7dca9c"
    global _linked_fn_packages_client_web_src_window_drag_reca_83ce7dca9c, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_83ce7dca9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_83ce7dca9c = True
    with state._heap.frame(state, (local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3, local_t2p_l162_8080691cd2_4, local_t2p_l163_2b47db7f96_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l158_d72a5b5a82_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l159_6525af1b89_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l163_2b47db7f96_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l160_dba3228c45_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l161_56399994a4_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l163_2b47db7f96_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_packages_client_web_src_window_drag_reca_abcf5c7828(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_packages_client_web_src_window_drag_reca_1a3c591c7e = False
def fn_packages_client_web_src_window_drag_reca_1a3c591c7e(state, local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2, local_t2p_l167_539316a31d_3, local_t2p_l168_b0cb593167_4, local_t2p_l169_cfb1510321_5, local_t2p_l170_ee05324780_6, local_t2p_l171_a234491217_7):
    "Generated function: fn_packages_client_web_src_window_drag_reca_1a3c591c7e"
    global _linked_fn_packages_client_web_src_window_drag_reca_1a3c591c7e, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f09182f196e, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_1a3c591c7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_1a3c591c7e = True
    with state._heap.frame(state, (local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1, local_t2p_l166_17780fbaaa_2, local_t2p_l167_539316a31d_3, local_t2p_l168_b0cb593167_4, local_t2p_l169_cfb1510321_5, local_t2p_l170_ee05324780_6, local_t2p_l171_a234491217_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("rows")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l172_329f1406cf_11 = value_11
                _roots.scopes[-1].append(local_t2p_l172_329f1406cf_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = _Cell("next")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l173_06567c6827_15 = value_15
                _roots.scopes[-1].append(local_t2p_l173_06567c6827_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("moved")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l174_40543aba3e_19 = value_19
                _roots.scopes[-1].append(local_t2p_l174_40543aba3e_19)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l164_eedf7b2887_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("body")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l175_9a4619eb6b_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l175_9a4619eb6b_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "removeAttribute"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l176_e12fe5541c_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_33)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_35 = local_t2p_l175_9a4619eb6b_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l176_e12fe5541c_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l177_6943ff4e80_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l177_6943ff4e80_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l175_9a4619eb6b_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l176_e12fe5541c_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("RECALL_MARK")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell("RECALL_MARK")
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_48, value_49, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _roots.keep(_Vector([value_52], 1))
                            local_t2p_l178_3fae759af4_53 = _roots.bind(_Cell(value_53))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = _roots.keep(local_t2p_l178_3fae759af4_53)
                        value_56 = value_55
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_42, value_44, value_46, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = value_58
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l172_329f1406cf_11
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_62 = _Cell("Array")
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(True)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l179_3f91bb9e57_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_64)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_66 = local_t2p_l179_3f91bb9e57_64
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = "from"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_67, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l180_1b5db7117d_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l179_3f91bb9e57_64
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l180_1b5db7117d_71
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_74, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l181_d33c509333_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l181_d33c509333_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = local_t2p_l181_d33c509333_77
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l179_3f91bb9e57_64
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = local_t2p_l180_1b5db7117d_71
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l164_eedf7b2887_0.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    local_t2p_l182_cadb927072_87 = value_87
                                    _roots.scopes[-1].append(local_t2p_l182_cadb927072_87)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_89 = local_t2p_l182_cadb927072_87
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = "querySelectorAll"
                                    value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_91,))
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_90, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    local_t2p_l183_c8ce4b4dfb_94 = value_94
                                    _roots.scopes[-1].append(local_t2p_l183_c8ce4b4dfb_94)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_96 = local_t2p_l182_cadb927072_87
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l183_c8ce4b4dfb_94
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_97, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l184_b59a86a168_100 = value_100
                                    _roots.scopes[-1].append(local_t2p_l184_b59a86a168_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_102 = local_t2p_l184_b59a86a168_100
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l182_cadb927072_87
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l183_c8ce4b4dfb_94
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_108 = state.global_packages_client_web_src_window_drag_reca_8f9ff36351.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell("ROW_SELECTOR")
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_109, value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _roots.keep(_Vector([value_112], 1))
                                        local_t2p_l185_cf50a3ed13_113 = _roots.bind(_Cell(value_113))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_115 = _roots.keep(local_t2p_l185_cf50a3ed13_113)
                                    value_116 = value_115
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_103, value_105, value_107, value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = value_118
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _roots.keep(_Vector([value_120], 1))
                            local_t2p_l186_9ff616a9ae_121 = _roots.bind(_Cell(value_121))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_123 = _roots.keep(local_t2p_l186_9ff616a9ae_121)
                        value_124 = value_123
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_80, value_82, value_84, value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_128)
            except (_Return, _Thrown) as _stmt_error:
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
                value_130 = local_t2p_l168_b0cb593167_4.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l172_329f1406cf_11
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _roots.keep(_Vector([value_139], 1))
                        local_t2p_l187_a8ac76b31e_140 = _roots.bind(_Cell(value_140))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = _roots.keep(local_t2p_l187_a8ac76b31e_140)
                    value_143 = value_142
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("watchBoxes")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(True)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_133, value_135, value_144, value_145, value_146)
                _stmt_stack[-1].append(value_147)
            except (_Return, _Thrown) as _stmt_error:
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
                value_148 = local_t2p_l173_06567c6827_15
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("Map")
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(True)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_150, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_154 = local_t2p_l172_329f1406cf_11
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                                _stmt_stack[-1].append(value_156)
                                local_t2p_l188_42f5e9db0d_156 = value_156
                                _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_156)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_158 = local_t2p_l188_42f5e9db0d_156
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = "map"
                                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_160,))
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_159, value_162)
                                _stmt_stack[-1].append(value_163)
                                local_t2p_l189_8a5c294126_163 = value_163
                                _roots.scopes[-1].append(local_t2p_l189_8a5c294126_163)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_165 = local_t2p_l188_42f5e9db0d_156
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = local_t2p_l189_8a5c294126_163
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_166, value_168)
                                _stmt_stack[-1].append(value_169)
                                local_t2p_l190_f685e4f0ec_169 = value_169
                                _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_169)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_171 = local_t2p_l190_f685e4f0ec_169
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = local_t2p_l188_42f5e9db0d_156
                            value_174 = _Cell(value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = local_t2p_l189_8a5c294126_163
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_177 = _Cell("")
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell("")
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(False)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(True)
                                    _stmt_stack[-1].append(value_181)
                                    def value_182():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn_packages_client_web_src_window_drag_reca_54d6a42e1c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_182()
                                        return _Function(fn_packages_client_web_src_window_drag_reca_54d6a42e1c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_54d6a42e1c), (state, ))
                                    value_183 = _roots.keep(value_182())
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_177, value_178, value_179, value_180, value_181, value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _roots.keep(_Vector([value_186], 1))
                                    local_t2p_l191_cb775d94fb_187 = _roots.bind(_Cell(value_187))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_189 = _roots.keep(local_t2p_l191_cb775d94fb_187)
                                value_190 = value_189
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_172, value_174, value_176, value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = value_192
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _roots.keep(_Vector([value_194], 1))
                        local_t2p_l192_b4c235048b_195 = _roots.bind(_Cell(value_195))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_197 = _roots.keep(local_t2p_l192_b4c235048b_195)
                    value_198 = value_197
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_153, value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_149, value_201)
            except (_Return, _Thrown) as _stmt_error:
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
                value_203 = local_t2p_l174_40543aba3e_19
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_205 = local_t2p_l172_329f1406cf_11
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell("length")
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_208, value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = local_t2p_l165_e9f40e69ab_1.get()
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("size")
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_215, value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_211, value_218)
                        value_220 = not (value_219)
                        value_221 = value_220
                        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_221,))
                        _stmt_stack[-1].append(value_222)
                        local_t2p_l193_447a231ebb_222 = value_222
                        _roots.scopes[-1].append(local_t2p_l193_447a231ebb_222)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_224 = local_t2p_l193_447a231ebb_222
                    value_225 = _Cell(value_224)
                    _stmt_stack[-1].append(value_225)
                    value_226 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_225)
                    if value_226:
                        value_228 = local_t2p_l193_447a231ebb_222
                        value_227 = value_228
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_229 = local_t2p_l172_329f1406cf_11
                                value_230 = _Cell(value_229)
                                _stmt_stack[-1].append(value_230)
                                value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                                _stmt_stack[-1].append(value_231)
                                local_t2p_l194_cfeac37c04_231 = value_231
                                _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_231)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_233 = local_t2p_l194_cfeac37c04_231
                                value_234 = _Cell(value_233)
                                _stmt_stack[-1].append(value_234)
                                value_235 = "some"
                                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_235,))
                                _stmt_stack[-1].append(value_236)
                                value_237 = _Cell(value_236)
                                _stmt_stack[-1].append(value_237)
                                value_238 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_234, value_237)
                                _stmt_stack[-1].append(value_238)
                                local_t2p_l195_c327a541d6_238 = value_238
                                _roots.scopes[-1].append(local_t2p_l195_c327a541d6_238)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_240 = local_t2p_l194_cfeac37c04_231
                                value_241 = _Cell(value_240)
                                _stmt_stack[-1].append(value_241)
                                value_242 = local_t2p_l195_c327a541d6_238
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_241, value_243)
                                _stmt_stack[-1].append(value_244)
                                local_t2p_l196_c7afb23433_244 = value_244
                                _roots.scopes[-1].append(local_t2p_l196_c7afb23433_244)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_246 = local_t2p_l196_c7afb23433_244
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = local_t2p_l194_cfeac37c04_231
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = local_t2p_l195_c327a541d6_238
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_252 = _Cell("")
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = _Cell("")
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = _Cell(False)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = _Cell(True)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = local_t2p_l165_e9f40e69ab_1.get()
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = local_t2p_l173_06567c6827_15
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    def value_261(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_packages_client_web_src_window_drag_reca_83ce7dca9c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_262 = capture0.get()
                                            value_263 = _Cell(value_262)
                                            value_264 = capture1.get()
                                            value_265 = _Cell(value_264)
                                            return value_261(value_263, value_265)
                                        return _Function(fn_packages_client_web_src_window_drag_reca_83ce7dca9c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_83ce7dca9c), (state, capture0, capture1,))
                                    value_266 = _roots.keep(value_261(value_258, value_260))
                                    value_267 = _Cell(value_266)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_252, value_253, value_254, value_255, value_256, value_267)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = _Cell(value_268)
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = _roots.keep(_Vector([value_269], 1))
                                    local_t2p_l197_205f8a75d2_270 = _roots.bind(_Cell(value_270))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_272 = _roots.keep(local_t2p_l197_205f8a75d2_270)
                                value_273 = value_272
                            value_274 = _Cell(value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_247, value_249, value_251, value_274)
                            _stmt_stack[-1].append(value_275)
                            value_276 = value_275
                        value_227 = value_276
                    value_277 = _roots.keep(value_227)
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_204, value_278)
            except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_280 = local_t2p_l173_06567c6827_15
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281)
                            _stmt_stack[-1].append(value_282)
                            local_t2p_l198_da5bf2b888_282 = value_282
                            _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_282)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_284 = local_t2p_l165_e9f40e69ab_1.get()
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = local_t2p_l198_da5bf2b888_282
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_285, value_287)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_289 = local_t2p_l198_da5bf2b888_282
                        value_290 = value_289
                    value_291 = _roots.keep(value_290)
            except (_Return, _Thrown) as _stmt_error:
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
                value_292 = local_t2p_l174_40543aba3e_19
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_295)
                if value_296:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_297 = local_t2p_l164_eedf7b2887_0.get()
                                _stmt_stack[-1].append(value_297)
                                value_298 = _Cell(value_297)
                                _stmt_stack[-1].append(value_298)
                                value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                                _stmt_stack[-1].append(value_299)
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = _Cell("body")
                                _stmt_stack[-1].append(value_301)
                                value_302 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_300, value_301)
                                _stmt_stack[-1].append(value_302)
                                local_t2p_l199_7c77063e68_302 = value_302
                                _roots.scopes[-1].append(local_t2p_l199_7c77063e68_302)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_304 = local_t2p_l199_7c77063e68_302
                                value_305 = _Cell(value_304)
                                _stmt_stack[-1].append(value_305)
                                value_306 = "setAttribute"
                                value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_306,))
                                _stmt_stack[-1].append(value_307)
                                value_308 = _Cell(value_307)
                                _stmt_stack[-1].append(value_308)
                                value_309 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_305, value_308)
                                _stmt_stack[-1].append(value_309)
                                local_t2p_l200_41909c15b8_309 = value_309
                                _roots.scopes[-1].append(local_t2p_l200_41909c15b8_309)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_311 = local_t2p_l199_7c77063e68_302
                                value_312 = _Cell(value_311)
                                _stmt_stack[-1].append(value_312)
                                value_313 = local_t2p_l200_41909c15b8_309
                                value_314 = _Cell(value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_312, value_314)
                                _stmt_stack[-1].append(value_315)
                                local_t2p_l201_6cec617665_315 = value_315
                                _roots.scopes[-1].append(local_t2p_l201_6cec617665_315)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_317 = local_t2p_l201_6cec617665_315
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = local_t2p_l199_7c77063e68_302
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            value_321 = local_t2p_l200_41909c15b8_309
                            value_322 = _Cell(value_321)
                            _stmt_stack[-1].append(value_322)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_323 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _Cell("RECALL_MARK")
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _Cell("RECALL_MARK")
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_324, value_325, value_326)
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = ""
                                    value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_329,))
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = _Cell(value_330)
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _roots.keep(_Vector([value_328, value_331], 2))
                                    local_t2p_l202_29620d5fd4_332 = _roots.bind(_Cell(value_332))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_334 = _roots.keep(local_t2p_l202_29620d5fd4_332)
                                value_335 = value_334
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_318, value_320, value_322, value_336)
                            _stmt_stack[-1].append(value_337)
                            value_338 = value_337
                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.scope_context:
                                try:
                                    value_339 = 0.0
                                    value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_339,))
                                    local_t2p_l203_4e0e49947a_340 = value_340
                                    _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_340)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_342 = local_t2p_l166_17780fbaaa_2.get()
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = local_t2p_l203_4e0e49947a_340
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_343, value_345)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_347 = local_t2p_l203_4e0e49947a_340
                                value_348 = value_347
                            value_349 = _roots.keep(value_348)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_350 = local_t2p_l167_539316a31d_3.get()
                        _stmt_stack[-1].append(value_350)
                        value_351 = _Cell(value_350)
                        _stmt_stack[-1].append(value_351)
                        value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell(value_352)
                        _stmt_stack[-1].append(value_353)
                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_354)
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        with _roots.heap.scope_context:
                            try:
                                value_356 = _Vector([], 0)
                                local_t2p_l204_5d2babe075_356 = _roots.bind(_Cell(value_356))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_358 = _roots.keep(local_t2p_l204_5d2babe075_356)
                            value_359 = value_358
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell("schedule")
                        _stmt_stack[-1].append(value_361)
                        value_362 = _Cell(True)
                        _stmt_stack[-1].append(value_362)
                        value_363 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_353, value_355, value_360, value_361, value_362)
                        _stmt_stack[-1].append(value_363)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_364)
                        return value_364
                    finally:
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
                value_365 = local_t2p_l166_17780fbaaa_2.get()
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell(value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = 0.0
                value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_369,))
                _stmt_stack[-1].append(value_370)
                value_371 = _Cell(value_370)
                _stmt_stack[-1].append(value_371)
                value_372 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_368, value_371)
                value_373 = value_372
                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_373,))
                _stmt_stack[-1].append(value_374)
                value_375 = _Cell(value_374)
                _stmt_stack[-1].append(value_375)
                value_376 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_375)
                if value_376:
                    try:
                        value_377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_377)
                        return value_377
                    finally:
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
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_378 = local_t2p_l166_17780fbaaa_2.get()
                            _stmt_stack[-1].append(value_378)
                            value_379 = _Cell(value_378)
                            _stmt_stack[-1].append(value_379)
                            value_380 = _Cell("grace")
                            _stmt_stack[-1].append(value_380)
                            value_381 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_379, value_380)
                            _stmt_stack[-1].append(value_381)
                            local_t2p_l205_1523613f66_381 = value_381
                            _roots.scopes[-1].append(local_t2p_l205_1523613f66_381)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_383 = local_t2p_l205_1523613f66_381
                                value_384 = _Cell(value_383)
                                _stmt_stack[-1].append(value_384)
                                value_385 = 1.0
                                value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_385,))
                                _stmt_stack[-1].append(value_386)
                                value_387 = _Cell(value_386)
                                _stmt_stack[-1].append(value_387)
                                value_388 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSubtract_356315____6f70862c4f(state, value_384, value_387)
                                _stmt_stack[-1].append(value_388)
                                local_t2p_l206_5d7f623191_388 = value_388
                                _roots.scopes[-1].append(local_t2p_l206_5d7f623191_388)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_390 = local_t2p_l166_17780fbaaa_2.get()
                                _stmt_stack[-1].append(value_390)
                                value_391 = _Cell(value_390)
                                _stmt_stack[-1].append(value_391)
                                value_392 = local_t2p_l206_5d7f623191_388
                                value_393 = _Cell(value_392)
                                _stmt_stack[-1].append(value_393)
                                value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_391, value_393)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_395 = local_t2p_l206_5d7f623191_388
                            value_396 = value_395
                        value_397 = _roots.keep(value_396)
                    value_398 = _roots.keep(value_397)
            except (_Return, _Thrown) as _stmt_error:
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
                value_399 = local_t2p_l167_539316a31d_3.get()
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400)
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell(value_401)
                _stmt_stack[-1].append(value_402)
                value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_403)
                value_404 = _Cell(value_403)
                _stmt_stack[-1].append(value_404)
                with _roots.heap.scope_context:
                    try:
                        value_405 = _Vector([], 0)
                        local_t2p_l207_f203ca8f52_405 = _roots.bind(_Cell(value_405))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_407 = _roots.keep(local_t2p_l207_f203ca8f52_405)
                    value_408 = value_407
                value_409 = _Cell(value_408)
                _stmt_stack[-1].append(value_409)
                value_410 = _Cell("schedule")
                _stmt_stack[-1].append(value_410)
                value_411 = _Cell(True)
                _stmt_stack[-1].append(value_411)
                value_412 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_402, value_404, value_409, value_410, value_411)
                _stmt_stack[-1].append(value_412)
            except (_Return, _Thrown) as _stmt_error:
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
                value_413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_413)
                return value_413
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_window_drag_reca_017203ed7c(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, local_t2p_l212_c44a312e45_4, local_t2p_l213_82c75efeee_5, local_t2p_l214_0cab2ba1c0_6, local_t2p_l215_d22d0faa12_7, local_t2p_l216_8c17a7d239_8):
    "Generated function: fn_packages_client_web_src_window_drag_reca_017203ed7c"
    with state._heap.frame(state, (local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, local_t2p_l212_c44a312e45_4, local_t2p_l213_82c75efeee_5, local_t2p_l214_0cab2ba1c0_6, local_t2p_l215_d22d0faa12_7, local_t2p_l216_8c17a7d239_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l208_22c452a454_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l209_724b6680cc_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l210_0f00f135c2_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l211_804722c2e7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l212_c44a312e45_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l216_8c17a7d239_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l213_82c75efeee_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l214_0cab2ba1c0_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_packages_client_web_src_window_drag_reca_1a3c591c7e(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_packages_client_web_src_window_drag_reca_7483b095b8 = False
def fn_packages_client_web_src_window_drag_reca_7483b095b8(state, local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, local_t2p_l220_e44eb8cb0e_3, local_t2p_l221_d6c300ab65_4):
    "Generated function: fn_packages_client_web_src_window_drag_reca_7483b095b8"
    global _linked_fn_packages_client_web_src_window_drag_reca_7483b095b8, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_7483b095b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_7483b095b8 = True
    with state._heap.frame(state, (local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, local_t2p_l220_e44eb8cb0e_3, local_t2p_l221_d6c300ab65_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_6 = state.global_packages_client_web_src_window_drag_reca_16dea51123.get()
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell("GRACE_FRAMES")
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                            _stmt_stack[-1].append(value_9)
                            local_t2p_l222_6f0d581dde_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l222_6f0d581dde_9)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_11 = local_t2p_l217_b4ca42f6f8_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l222_6f0d581dde_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_12, value_14)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_16 = local_t2p_l222_6f0d581dde_9
                        value_17 = value_16
                    value_18 = _roots.keep(value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l218_d0778f7314_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = _Vector([], 0)
                        local_t2p_l223_5ab93ccfa9_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l223_5ab93ccfa9_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("schedule")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_22, value_24, value_29, value_30, value_31)
                _stmt_stack[-1].append(value_32)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_33)
                return value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_window_drag_reca_90d2e40c75(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3, local_t2p_l228_6a7fb1bc94_4, local_t2p_l229_5aaa784563_5):
    "Generated function: fn_packages_client_web_src_window_drag_reca_90d2e40c75"
    with state._heap.frame(state, (local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3, local_t2p_l228_6a7fb1bc94_4, local_t2p_l229_5aaa784563_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l224_cf6aece5de_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l225_a8efe57cb0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l229_5aaa784563_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l226_6c9e9c148d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l227_2d4d13c241_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_packages_client_web_src_window_drag_reca_7483b095b8(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_packages_client_web_src_window_drag_reca_5e5ba81635 = False
def fn_packages_client_web_src_window_drag_reca_5e5ba81635(state, local_t2p_l230_8e22a7c75d_0, local_t2p_l231_a364d5672e_1, local_t2p_l232_30d45adcf1_2, local_t2p_l233_e0ea624ee3_3, local_t2p_l234_99f8724dff_4, local_t2p_l235_26c22d455c_5, local_t2p_l236_fe30b3e5b5_6):
    "Generated function: fn_packages_client_web_src_window_drag_reca_5e5ba81635"
    global _linked_fn_packages_client_web_src_window_drag_reca_5e5ba81635, unit_3d0c4d3b503e, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_5e5ba81635:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_5e5ba81635 = True
    with state._heap.frame(state, (local_t2p_l230_8e22a7c75d_0, local_t2p_l231_a364d5672e_1, local_t2p_l232_30d45adcf1_2, local_t2p_l233_e0ea624ee3_3, local_t2p_l234_99f8724dff_4, local_t2p_l235_26c22d455c_5, local_t2p_l236_fe30b3e5b5_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_8 = False
                            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_8,))
                            local_t2p_l237_c486ecb3d7_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l230_8e22a7c75d_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l237_c486ecb3d7_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_12, value_14)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_16 = local_t2p_l237_c486ecb3d7_9
                        value_17 = value_16
                    value_18 = _roots.keep(value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_19 = _Cell("undefined")
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_19, value_20)
                            _stmt_stack[-1].append(value_21)
                            local_t2p_l238_82cc8a8f4f_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_21)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_23 = local_t2p_l232_30d45adcf1_2.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l238_82cc8a8f4f_21
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_24, value_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_28 = local_t2p_l238_82cc8a8f4f_21
                        value_29 = value_28
                    value_30 = _roots.keep(value_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l231_a364d5672e_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_34)
                if value_35:
                    try:
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_36)
                        return value_36
                    finally:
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
                value_37 = local_t2p_l233_e0ea624ee3_3.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = _Vector([], 0)
                        local_t2p_l239_4a1fc9c484_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l239_4a1fc9c484_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("measure")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_40, value_42, value_47, value_48, value_49)
                _stmt_stack[-1].append(value_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_51)
                return value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_window_drag_reca_a01e904744(state, local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1, local_t2p_l242_b6edf2537f_2, local_t2p_l243_ca8ea9adc4_3, local_t2p_l244_a1c0e986e2_4, local_t2p_l245_2dbae27358_5, local_t2p_l246_0cb76d6b74_6, local_t2p_l247_8ba40fafca_7):
    "Generated function: fn_packages_client_web_src_window_drag_reca_a01e904744"
    with state._heap.frame(state, (local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1, local_t2p_l242_b6edf2537f_2, local_t2p_l243_ca8ea9adc4_3, local_t2p_l244_a1c0e986e2_4, local_t2p_l245_2dbae27358_5, local_t2p_l246_0cb76d6b74_6, local_t2p_l247_8ba40fafca_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l240_b2de68daa3_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l241_ea025e53d8_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l242_b6edf2537f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l243_ca8ea9adc4_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l247_8ba40fafca_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l244_a1c0e986e2_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l245_2dbae27358_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_packages_client_web_src_window_drag_reca_5e5ba81635(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_9071d6c2ac = False
def fn_packages_client_web_src_window_drag_reca_9071d6c2ac(state, local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, local_t2p_l251_ee109d0e5e_3, local_t2p_l252_8ef0626be3_4, local_t2p_l253_976a7ba71d_5, local_t2p_l254_9eb1c5a67d_6, local_t2p_l255_f3b5395029_7):
    "Generated function: fn_packages_client_web_src_window_drag_reca_9071d6c2ac"
    global _linked_fn_packages_client_web_src_window_drag_reca_9071d6c2ac, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_9071d6c2ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_9071d6c2ac = True
    with state._heap.frame(state, (local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, local_t2p_l251_ee109d0e5e_3, local_t2p_l252_8ef0626be3_4, local_t2p_l253_976a7ba71d_5, local_t2p_l254_9eb1c5a67d_6, local_t2p_l255_f3b5395029_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l249_fdaedc4341_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_12)
                if value_13:
                    try:
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_14)
                        return value_14
                    finally:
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
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_15 = True
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                            local_t2p_l256_f6bd75e590_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_16)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l249_fdaedc4341_1.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l256_f6bd75e590_16
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_23 = local_t2p_l256_f6bd75e590_16
                        value_24 = value_23
                    value_25 = _roots.keep(value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l248_babe08786a_0.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_32 = _Cell("")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell("")
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(False)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(True)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l249_fdaedc4341_1.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l250_56655f14ae_2.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l251_ee109d0e5e_3.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l252_8ef0626be3_4.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    def value_45(capture0, capture1, capture2, capture3):
                                        def invoke(argument4, argument5, argument6, argument7):
                                            return fn_packages_client_web_src_window_drag_reca_a01e904744(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                        def clone():
                                            value_46 = capture0.get()
                                            value_47 = _Cell(value_46)
                                            value_48 = capture1.get()
                                            value_49 = _Cell(value_48)
                                            value_50 = capture2.get()
                                            value_51 = _Cell(value_50)
                                            value_52 = capture3.get()
                                            value_53 = _Cell(value_52)
                                            return value_45(value_47, value_49, value_51, value_53)
                                        return _Function(fn_packages_client_web_src_window_drag_reca_a01e904744, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_a01e904744), (state, capture0, capture1, capture2, capture3,))
                                    value_54 = _roots.keep(value_45(value_38, value_40, value_42, value_44))
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_32, value_33, value_34, value_35, value_36, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _roots.keep(_Vector([value_57], 1))
                                    local_t2p_l257_5f50f1db47_58 = _roots.bind(_Cell(value_58))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_60 = _roots.keep(local_t2p_l257_5f50f1db47_58)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell("scheduleFrame")
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(True)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_29, value_31, value_62, value_63, value_64)
                            _stmt_stack[-1].append(value_65)
                            local_t2p_l258_e93f55970c_65 = value_65
                            _roots.scopes[-1].append(local_t2p_l258_e93f55970c_65)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_67 = local_t2p_l251_ee109d0e5e_3.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l258_e93f55970c_65
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_68, value_70)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = local_t2p_l258_e93f55970c_65
                        value_73 = value_72
                    value_74 = _roots.keep(value_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_window_drag_reca_5f564641c4(state, local_t2p_l259_a965fa378c_0, local_t2p_l260_14554628c3_1, local_t2p_l261_2cf8e99793_2, local_t2p_l262_1a84a42345_3, local_t2p_l263_8a9df07565_4, local_t2p_l264_f5e4a8caf5_5, local_t2p_l265_b22032509d_6, local_t2p_l266_fee92970db_7, local_t2p_l267_652bd99482_8):
    "Generated function: fn_packages_client_web_src_window_drag_reca_5f564641c4"
    with state._heap.frame(state, (local_t2p_l259_a965fa378c_0, local_t2p_l260_14554628c3_1, local_t2p_l261_2cf8e99793_2, local_t2p_l262_1a84a42345_3, local_t2p_l263_8a9df07565_4, local_t2p_l264_f5e4a8caf5_5, local_t2p_l265_b22032509d_6, local_t2p_l266_fee92970db_7, local_t2p_l267_652bd99482_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l259_a965fa378c_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l260_14554628c3_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l261_2cf8e99793_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l262_1a84a42345_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l263_8a9df07565_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l267_652bd99482_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l264_f5e4a8caf5_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l265_b22032509d_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_packages_client_web_src_window_drag_reca_9071d6c2ac(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_packages_client_web_src_window_drag_reca_22d6de40d1 = False
def fn_packages_client_web_src_window_drag_reca_22d6de40d1(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3, local_t2p_l272_de3e04135b_4, local_t2p_l273_599ca134c8_5, local_t2p_l274_814c01004e_6):
    "Generated function: fn_packages_client_web_src_window_drag_reca_22d6de40d1"
    global _linked_fn_packages_client_web_src_window_drag_reca_22d6de40d1, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_window_drag_reca_22d6de40d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_window_drag_reca_22d6de40d1 = True
    with state._heap.frame(state, (local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3, local_t2p_l272_de3e04135b_4, local_t2p_l273_599ca134c8_5, local_t2p_l274_814c01004e_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l269_2fffba3d24_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l275_13f950b6f8_12 = _roots.bind(_Cell(value_12))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = local_t2p_l275_13f950b6f8_12.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(0.0)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_15, value_16)
                        local_t2p_l276_55f02fefb6_17 = value_17
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_21 = local_t2p_l276_55f02fefb6_17
                                            value_22 = value_21 >= 0.0
                                            value_23 = value_22
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_23:
                                            break
                                        try:
                                            def value_24():
                                                nonlocal local_t2p_l276_55f02fefb6_17
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_25 = local_t2p_l275_13f950b6f8_12.get()
                                                        _stmt_stack[-1].append(value_25)
                                                        value_26 = _Cell(value_25)
                                                        _stmt_stack[-1].append(value_26)
                                                        value_27 = local_t2p_l276_55f02fefb6_17
                                                        value_28 = _Cell(value_27)
                                                        _stmt_stack[-1].append(value_28)
                                                        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_26, value_28)
                                                        _stmt_stack[-1].append(value_29)
                                                        value_30 = _Cell(value_29)
                                                        _stmt_stack[-1].append(value_30)
                                                        value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_30)
                                                        _stmt_stack[-1].append(value_31)
                                                        local_t2p_l277_0aa4415d08_31 = _roots.bind(_Cell(value_31))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l278_ed361bf816_32 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_34 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_36 = local_t2p_l277_0aa4415d08_31.get()
                                                                            _stmt_stack[-1].append(value_36)
                                                                            value_37 = _Cell(value_36)
                                                                            _stmt_stack[-1].append(value_37)
                                                                            value_38 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_38)
                                                                            value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_37, value_38)
                                                                            _stmt_stack[-1].append(value_39)
                                                                            local_t2p_l278_ed361bf816_32.value = value_39
                                                                    except _Thrown as value_35:
                                                                        if value_35.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l279_6d31a1df08_39 = _roots.bind(_Cell(value_35.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_41 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_43():
                                                                                                nonlocal local_t2p_l276_55f02fefb6_17
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_44 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_46 = local_t2p_l277_0aa4415d08_31.get()
                                                                                                                _stmt_stack[-1].append(value_46)
                                                                                                                value_47 = _Cell(value_46)
                                                                                                                _stmt_stack[-1].append(value_47)
                                                                                                                value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_47)
                                                                                                        except _Thrown as value_45:
                                                                                                            if value_45.type_key == "_exception_1aae260824799b":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l280_ccb2842d97_48 = _roots.bind(_Cell(value_45.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_45:
                                                                                                        value_44 = value_45
                                                                                                    if not isinstance(value_44, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_44):
                                                                                                                pass
                                                                                                        except BaseException as value_45:
                                                                                                            value_44 = value_45
                                                                                                    if value_44 is not None:
                                                                                                        raise value_44
                                                                                            value_43()
                                                                                        except _Thrown as value_42:
                                                                                            if value_42.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l281_864fd093f5_49 = _roots.bind(_Cell(value_42.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_42:
                                                                                        value_41 = value_42
                                                                                    if not isinstance(value_41, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_41):
                                                                                                pass
                                                                                        except BaseException as value_42:
                                                                                            value_41 = value_42
                                                                                    if value_41 is not None:
                                                                                        raise value_41
                                                                                with _roots.heap.statement_context:
                                                                                    value_51 = local_t2p_l279_6d31a1df08_39.get()
                                                                                    _stmt_stack[-1].append(value_51)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_51, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_35:
                                                                    value_34 = value_35
                                                                if not isinstance(value_34, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_34):
                                                                            pass
                                                                    except BaseException as value_35:
                                                                        value_34 = value_35
                                                                if value_34 is not None:
                                                                    raise value_34
                                                            value_52 = local_t2p_l278_ed361bf816_32.get()
                                                            _stmt_stack[-1].append(value_52)
                                                            value_53 = value_52
                                                        local_t2p_l282_eccd916f33_53 = value_53
                                                        _roots.scopes[-1].append(local_t2p_l282_eccd916f33_53)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l283_a60f7df81f_54 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_56 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_58 = local_t2p_l277_0aa4415d08_31.get()
                                                                            _stmt_stack[-1].append(value_58)
                                                                            value_59 = _Cell(value_58)
                                                                            _stmt_stack[-1].append(value_59)
                                                                            value_60 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_60)
                                                                            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_59, value_60)
                                                                            _stmt_stack[-1].append(value_61)
                                                                            local_t2p_l283_a60f7df81f_54.value = value_61
                                                                    except _Thrown as value_57:
                                                                        if value_57.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l284_dfa7d30a39_61 = _roots.bind(_Cell(value_57.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_63 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_65():
                                                                                                nonlocal local_t2p_l276_55f02fefb6_17
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_66 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_68 = local_t2p_l277_0aa4415d08_31.get()
                                                                                                                _stmt_stack[-1].append(value_68)
                                                                                                                value_69 = _Cell(value_68)
                                                                                                                _stmt_stack[-1].append(value_69)
                                                                                                                value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_69)
                                                                                                        except _Thrown as value_67:
                                                                                                            if value_67.type_key == "_exception_1aae260824799b":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l285_2425caa580_70 = _roots.bind(_Cell(value_67.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_67:
                                                                                                        value_66 = value_67
                                                                                                    if not isinstance(value_66, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_66):
                                                                                                                pass
                                                                                                        except BaseException as value_67:
                                                                                                            value_66 = value_67
                                                                                                    if value_66 is not None:
                                                                                                        raise value_66
                                                                                            value_65()
                                                                                        except _Thrown as value_64:
                                                                                            if value_64.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l286_8dc26dbca8_71 = _roots.bind(_Cell(value_64.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_64:
                                                                                        value_63 = value_64
                                                                                    if not isinstance(value_63, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_63):
                                                                                                pass
                                                                                        except BaseException as value_64:
                                                                                            value_63 = value_64
                                                                                    if value_63 is not None:
                                                                                        raise value_63
                                                                                with _roots.heap.statement_context:
                                                                                    value_73 = local_t2p_l284_dfa7d30a39_61.get()
                                                                                    _stmt_stack[-1].append(value_73)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_73, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_57:
                                                                    value_56 = value_57
                                                                if not isinstance(value_56, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_56):
                                                                            pass
                                                                    except BaseException as value_57:
                                                                        value_56 = value_57
                                                                if value_56 is not None:
                                                                    raise value_56
                                                            value_74 = local_t2p_l283_a60f7df81f_54.get()
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = value_74
                                                        local_t2p_l287_01dde00aec_75 = value_75
                                                        _roots.scopes[-1].append(local_t2p_l287_01dde00aec_75)
                                                    with _roots.heap.statement_context:
                                                        value_77 = local_t2p_l277_0aa4415d08_31.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _Cell(value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_78, value_79)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_81 = local_t2p_l274_814c01004e_6.get()
                                                                local_t2p_l288_8122bdc4d3_81 = value_81
                                                                _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_81)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_83 = local_t2p_l288_8122bdc4d3_81
                                                                value_84 = _Cell(value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = "includes"
                                                                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_85,))
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = _Cell(value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_84, value_87)
                                                                _stmt_stack[-1].append(value_88)
                                                                local_t2p_l289_4cb4af9464_88 = value_88
                                                                _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_88)
                                                            with _roots.heap.statement_context:
                                                                value_90 = local_t2p_l288_8122bdc4d3_81
                                                                value_91 = _Cell(value_90)
                                                                _stmt_stack[-1].append(value_91)
                                                                value_92 = local_t2p_l289_4cb4af9464_88
                                                                value_93 = _Cell(value_92)
                                                                _stmt_stack[-1].append(value_93)
                                                                value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_91, value_93)
                                                                _stmt_stack[-1].append(value_94)
                                                                local_t2p_l290_3751000242_94 = value_94
                                                                _roots.scopes[-1].append(local_t2p_l290_3751000242_94)
                                                            value_96 = local_t2p_l290_3751000242_94
                                                            value_97 = _Cell(value_96)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = local_t2p_l288_8122bdc4d3_81
                                                            value_99 = _Cell(value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = local_t2p_l289_4cb4af9464_88
                                                            value_101 = _Cell(value_100)
                                                            _stmt_stack[-1].append(value_101)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_102 = local_t2p_l282_eccd916f33_53
                                                                    value_103 = _Cell(value_102)
                                                                    value_104 = _Vector([value_103], 1)
                                                                    local_t2p_l291_5809a249c8_104 = _roots.bind(_Cell(value_104))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_106 = _roots.keep(local_t2p_l291_5809a249c8_104)
                                                                value_107 = value_106
                                                            value_108 = _Cell(value_107)
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_97, value_99, value_101, value_108)
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = value_109
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_111)
                                                        if value_112:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_113 = local_t2p_l287_01dde00aec_75
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_117 = _Vector([], 0)
                                                                local_t2p_l292_88a9b18506_117 = _roots.bind(_Cell(value_117))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_119 = _roots.keep(local_t2p_l292_88a9b18506_117)
                                                            value_120 = value_119
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = _Cell("dispose")
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = _Cell(True)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_114, value_116, value_121, value_122, value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_125 = local_t2p_l269_2fffba3d24_1.get()
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = _Cell(value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                                                _stmt_stack[-1].append(value_127)
                                                                local_t2p_l293_f687b2b006_127 = value_127
                                                                _roots.scopes[-1].append(local_t2p_l293_f687b2b006_127)
                                                            with _roots.heap.statement_context:
                                                                value_129 = local_t2p_l293_f687b2b006_127
                                                                value_130 = _Cell(value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = "delete"
                                                                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_131,))
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _Cell(value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_130, value_133)
                                                                _stmt_stack[-1].append(value_134)
                                                                local_t2p_l294_45012bf809_134 = value_134
                                                                _roots.scopes[-1].append(local_t2p_l294_45012bf809_134)
                                                            with _roots.heap.statement_context:
                                                                value_136 = local_t2p_l293_f687b2b006_127
                                                                value_137 = _Cell(value_136)
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = local_t2p_l294_45012bf809_134
                                                                value_139 = _Cell(value_138)
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_137, value_139)
                                                                _stmt_stack[-1].append(value_140)
                                                                local_t2p_l295_2000fa4f39_140 = value_140
                                                                _roots.scopes[-1].append(local_t2p_l295_2000fa4f39_140)
                                                            value_142 = local_t2p_l295_2000fa4f39_140
                                                            value_143 = _Cell(value_142)
                                                            _stmt_stack[-1].append(value_143)
                                                            value_144 = local_t2p_l293_f687b2b006_127
                                                            value_145 = _Cell(value_144)
                                                            _stmt_stack[-1].append(value_145)
                                                            value_146 = local_t2p_l294_45012bf809_134
                                                            value_147 = _Cell(value_146)
                                                            _stmt_stack[-1].append(value_147)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_148 = local_t2p_l282_eccd916f33_53
                                                                    value_149 = _Cell(value_148)
                                                                    value_150 = _Vector([value_149], 1)
                                                                    local_t2p_l296_e9b6d1fa5b_150 = _roots.bind(_Cell(value_150))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_152 = _roots.keep(local_t2p_l296_e9b6d1fa5b_150)
                                                                value_153 = value_152
                                                            value_154 = _Cell(value_153)
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_143, value_145, value_147, value_154)
                                                            _stmt_stack[-1].append(value_155)
                                                            value_156 = value_155
                                            value_24()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_157():
                                                nonlocal local_t2p_l276_55f02fefb6_17
                                                _stmt_stack.append([])
                                                try:
                                                    value_158 = local_t2p_l275_13f950b6f8_12.get()
                                                    _stmt_stack[-1].append(value_158)
                                                    value_159 = _Cell(value_158)
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = local_t2p_l276_55f02fefb6_17
                                                    value_161 = value_160 + 1.0
                                                    value_162 = _Cell(value_161)
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_159, value_162)
                                                    local_t2p_l276_55f02fefb6_17 = value_163
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_157()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_20:
                                if value_20.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l297_2848b409cc_163 = _roots.bind(_Cell(value_20.value))
                                        with _roots.heap.statement_context:
                                            value_165 = None
                                            try:
                                                try:
                                                    def value_167():
                                                        nonlocal local_t2p_l276_55f02fefb6_17
                                                        with _roots.heap.statement_context:
                                                            value_168 = local_t2p_l275_13f950b6f8_12.get()
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = _Cell(value_168)
                                                            _stmt_stack[-1].append(value_169)
                                                            value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_169)
                                                    value_167()
                                                except _Thrown as value_166:
                                                    if value_166.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l298_485020c907_170 = _roots.bind(_Cell(value_166.value))
                                                    else:
                                                        raise
                                            except BaseException as value_166:
                                                value_165 = value_166
                                            if not isinstance(value_165, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_165):
                                                        pass
                                                except BaseException as value_166:
                                                    value_165 = value_166
                                            if value_165 is not None:
                                                raise value_165
                                        _stmt_stack.append([])
                                        try:
                                            value_172 = local_t2p_l297_2848b409cc_163.get()
                                            _stmt_stack[-1].append(value_172)
                                            raise _Thrown("_exception_1aae260824799b", value_172, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_20:
                            value_19 = value_20
                        if not isinstance(value_19, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_19):
                                    _stmt_stack.append([])
                                    try:
                                        value_173 = local_t2p_l275_13f950b6f8_12.get()
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_174)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_20:
                                value_19 = value_20
                        if value_19 is not None:
                            raise value_19
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l274_814c01004e_6.get()
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_177)
                        _stmt_stack[-1].append(value_178)
                        local_t2p_l299_75376850f1_178 = _roots.bind(_Cell(value_178))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_180 = local_t2p_l299_75376850f1_178.get()
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(0.0)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_181, value_182)
                        local_t2p_l300_5837fcac6d_183 = value_183
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_185 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_187 = local_t2p_l300_5837fcac6d_183
                                            value_188 = value_187 >= 0.0
                                            value_189 = value_188
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_189:
                                            break
                                        try:
                                            def value_190():
                                                nonlocal local_t2p_l300_5837fcac6d_183
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_191 = local_t2p_l299_75376850f1_178.get()
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = _Cell(value_191)
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = local_t2p_l300_5837fcac6d_183
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_192, value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        local_t2p_l301_ffbfeb1fe0_195 = value_195
                                                        _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_195)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_197 = local_t2p_l269_2fffba3d24_1.get()
                                                                _stmt_stack[-1].append(value_197)
                                                                value_198 = _Cell(value_197)
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                local_t2p_l302_10e8864d93_199 = value_199
                                                                _roots.scopes[-1].append(local_t2p_l302_10e8864d93_199)
                                                            with _roots.heap.statement_context:
                                                                value_201 = local_t2p_l302_10e8864d93_199
                                                                value_202 = _Cell(value_201)
                                                                _stmt_stack[-1].append(value_202)
                                                                value_203 = "has"
                                                                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_203,))
                                                                _stmt_stack[-1].append(value_204)
                                                                value_205 = _Cell(value_204)
                                                                _stmt_stack[-1].append(value_205)
                                                                value_206 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_202, value_205)
                                                                _stmt_stack[-1].append(value_206)
                                                                local_t2p_l303_3e82642130_206 = value_206
                                                                _roots.scopes[-1].append(local_t2p_l303_3e82642130_206)
                                                            with _roots.heap.statement_context:
                                                                value_208 = local_t2p_l302_10e8864d93_199
                                                                value_209 = _Cell(value_208)
                                                                _stmt_stack[-1].append(value_209)
                                                                value_210 = local_t2p_l303_3e82642130_206
                                                                value_211 = _Cell(value_210)
                                                                _stmt_stack[-1].append(value_211)
                                                                value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_209, value_211)
                                                                _stmt_stack[-1].append(value_212)
                                                                local_t2p_l304_f7bf752b09_212 = value_212
                                                                _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_212)
                                                            value_214 = local_t2p_l304_f7bf752b09_212
                                                            value_215 = _Cell(value_214)
                                                            _stmt_stack[-1].append(value_215)
                                                            value_216 = local_t2p_l302_10e8864d93_199
                                                            value_217 = _Cell(value_216)
                                                            _stmt_stack[-1].append(value_217)
                                                            value_218 = local_t2p_l303_3e82642130_206
                                                            value_219 = _Cell(value_218)
                                                            _stmt_stack[-1].append(value_219)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_220 = local_t2p_l301_ffbfeb1fe0_195
                                                                    value_221 = _Cell(value_220)
                                                                    value_222 = _Vector([value_221], 1)
                                                                    local_t2p_l305_b60955803d_222 = _roots.bind(_Cell(value_222))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_224 = _roots.keep(local_t2p_l305_b60955803d_222)
                                                                value_225 = value_224
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_215, value_217, value_219, value_226)
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = value_227
                                                        value_229 = _Cell(value_228)
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_229)
                                                        if value_230:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_231 = local_t2p_l269_2fffba3d24_1.get()
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = _Cell(value_231)
                                                                _stmt_stack[-1].append(value_232)
                                                                value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232)
                                                                _stmt_stack[-1].append(value_233)
                                                                local_t2p_l306_e215249c92_233 = value_233
                                                                _roots.scopes[-1].append(local_t2p_l306_e215249c92_233)
                                                            with _roots.heap.statement_context:
                                                                value_235 = local_t2p_l306_e215249c92_233
                                                                value_236 = _Cell(value_235)
                                                                _stmt_stack[-1].append(value_236)
                                                                value_237 = "set"
                                                                value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_237,))
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = _Cell(value_238)
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_236, value_239)
                                                                _stmt_stack[-1].append(value_240)
                                                                local_t2p_l307_165bfd6498_240 = value_240
                                                                _roots.scopes[-1].append(local_t2p_l307_165bfd6498_240)
                                                            with _roots.heap.statement_context:
                                                                value_242 = local_t2p_l306_e215249c92_233
                                                                value_243 = _Cell(value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = local_t2p_l307_165bfd6498_240
                                                                value_245 = _Cell(value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_243, value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                local_t2p_l308_3e54626ab3_246 = value_246
                                                                _roots.scopes[-1].append(local_t2p_l308_3e54626ab3_246)
                                                            value_248 = local_t2p_l308_3e54626ab3_246
                                                            value_249 = _Cell(value_248)
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = local_t2p_l306_e215249c92_233
                                                            value_251 = _Cell(value_250)
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = local_t2p_l307_165bfd6498_240
                                                            value_253 = _Cell(value_252)
                                                            _stmt_stack[-1].append(value_253)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_254 = local_t2p_l301_ffbfeb1fe0_195
                                                                    value_255 = _Cell(value_254)
                                                                    _stmt_stack[-1].append(value_255)
                                                                    value_256 = local_t2p_l268_7121389634_0.get()
                                                                    _stmt_stack[-1].append(value_256)
                                                                    value_257 = _Cell(value_256)
                                                                    _stmt_stack[-1].append(value_257)
                                                                    value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                                                    _stmt_stack[-1].append(value_258)
                                                                    value_259 = _Cell(value_258)
                                                                    _stmt_stack[-1].append(value_259)
                                                                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                    _stmt_stack[-1].append(value_260)
                                                                    value_261 = _Cell(value_260)
                                                                    _stmt_stack[-1].append(value_261)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_262 = local_t2p_l301_ffbfeb1fe0_195
                                                                            value_263 = _Cell(value_262)
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = local_t2p_l270_e75ef8568a_2.get()
                                                                            _stmt_stack[-1].append(value_264)
                                                                            value_265 = _Cell(value_264)
                                                                            _stmt_stack[-1].append(value_265)
                                                                            value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265)
                                                                            _stmt_stack[-1].append(value_266)
                                                                            value_267 = _Cell(value_266)
                                                                            _stmt_stack[-1].append(value_267)
                                                                            value_268 = _roots.keep(_Vector([value_263, value_267], 2))
                                                                            local_t2p_l309_1a90556cb8_268 = _roots.bind(_Cell(value_268))
                                                                        value_270 = _roots.keep(local_t2p_l309_1a90556cb8_268)
                                                                        value_271 = value_270
                                                                    value_272 = _Cell(value_271)
                                                                    _stmt_stack[-1].append(value_272)
                                                                    value_273 = _Cell("watchBox")
                                                                    _stmt_stack[-1].append(value_273)
                                                                    value_274 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_259, value_261, value_272, value_273, value_274)
                                                                    _stmt_stack[-1].append(value_275)
                                                                    value_276 = _Cell(value_275)
                                                                    _stmt_stack[-1].append(value_276)
                                                                    value_277 = _roots.keep(_Vector([value_255, value_276], 2))
                                                                    local_t2p_l310_3975a271aa_277 = _roots.bind(_Cell(value_277))
                                                                value_279 = _roots.keep(local_t2p_l310_3975a271aa_277)
                                                                value_280 = value_279
                                                            value_281 = _Cell(value_280)
                                                            _stmt_stack[-1].append(value_281)
                                                            value_282 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_249, value_251, value_253, value_281)
                                                            _stmt_stack[-1].append(value_282)
                                                            value_283 = value_282
                                            value_190()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_284():
                                                nonlocal local_t2p_l300_5837fcac6d_183
                                                _stmt_stack.append([])
                                                try:
                                                    value_285 = local_t2p_l299_75376850f1_178.get()
                                                    _stmt_stack[-1].append(value_285)
                                                    value_286 = _Cell(value_285)
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = local_t2p_l300_5837fcac6d_183
                                                    value_288 = value_287 + 1.0
                                                    value_289 = _Cell(value_288)
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_286, value_289)
                                                    local_t2p_l300_5837fcac6d_183 = value_290
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_284()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_186:
                                if value_186.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l311_53ad2dc0e0_290 = _roots.bind(_Cell(value_186.value))
                                        with _roots.heap.statement_context:
                                            value_292 = None
                                            try:
                                                try:
                                                    def value_294():
                                                        nonlocal local_t2p_l300_5837fcac6d_183
                                                        with _roots.heap.statement_context:
                                                            value_295 = local_t2p_l299_75376850f1_178.get()
                                                            _stmt_stack[-1].append(value_295)
                                                            value_296 = _Cell(value_295)
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_296)
                                                    value_294()
                                                except _Thrown as value_293:
                                                    if value_293.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l312_ab6f8b126c_297 = _roots.bind(_Cell(value_293.value))
                                                    else:
                                                        raise
                                            except BaseException as value_293:
                                                value_292 = value_293
                                            if not isinstance(value_292, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_292):
                                                        pass
                                                except BaseException as value_293:
                                                    value_292 = value_293
                                            if value_292 is not None:
                                                raise value_292
                                        _stmt_stack.append([])
                                        try:
                                            value_299 = local_t2p_l311_53ad2dc0e0_290.get()
                                            _stmt_stack[-1].append(value_299)
                                            raise _Thrown("_exception_1aae260824799b", value_299, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_186:
                            value_185 = value_186
                        if not isinstance(value_185, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_185):
                                    _stmt_stack.append([])
                                    try:
                                        value_300 = local_t2p_l299_75376850f1_178.get()
                                        _stmt_stack[-1].append(value_300)
                                        value_301 = _Cell(value_300)
                                        _stmt_stack[-1].append(value_301)
                                        value_302 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_301)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_186:
                                value_185 = value_186
                        if value_185 is not None:
                            raise value_185
            _stmt_stack.append([])
            try:
                value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_303)
                raise _Return(value_303)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_c7709f6ae8 = False
def fn_packages_client_web_src_window_drag_reca_c7709f6ae8(state, local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l315_124c45f2b1_2, local_t2p_l316_152145f1e3_3, local_t2p_l317_421895d534_4, local_t2p_l318_9016ab678c_5, local_t2p_l319_55f9447d0a_6):
    "Generated function: fn_packages_client_web_src_window_drag_reca_c7709f6ae8"
    global _linked_fn_packages_client_web_src_window_drag_reca_c7709f6ae8, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_c7709f6ae8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_c7709f6ae8 = True
    with state._heap.frame(state, (local_t2p_l313_f74b5ddcdd_0, local_t2p_l314_1c638b37ab_1, local_t2p_l315_124c45f2b1_2, local_t2p_l316_152145f1e3_3, local_t2p_l317_421895d534_4, local_t2p_l318_9016ab678c_5, local_t2p_l319_55f9447d0a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l313_f74b5ddcdd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l314_1c638b37ab_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l315_124c45f2b1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l319_55f9447d0a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l316_152145f1e3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l317_421895d534_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l319_55f9447d0a_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_packages_client_web_src_window_drag_reca_22d6de40d1(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_dbae628df4 = False
def fn_packages_client_web_src_window_drag_reca_dbae628df4(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_dbae628df4"
    global _linked_fn_packages_client_web_src_window_drag_reca_dbae628df4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_dbae628df4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_dbae628df4 = True
    with state._heap.frame(state, (local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l323_ed570822ba_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Element")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_99045____bf6da7cd20(state, value_6, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_19)
                if value_20:
                    try:
                        value_21 = False
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_21,))
                        _roots.operands[0].append(value_22)
                        return value_22
                    finally:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l323_ed570822ba_3.get()
                                local_t2p_l324_b4cf9a5979_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l324_b4cf9a5979_23)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l324_b4cf9a5979_23
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = "closest"
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_27,))
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_26, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l325_70cef00322_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l325_70cef00322_30)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_32 = local_t2p_l324_b4cf9a5979_23
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l325_70cef00322_30
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_33, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l326_c078a6d1d4_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l326_c078a6d1d4_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = local_t2p_l326_c078a6d1d4_36
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l324_b4cf9a5979_23
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l325_70cef00322_30
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_44 = state.global_packages_client_web_src_window_drag_reca_8f9ff36351.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("ROW_SELECTOR")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _roots.keep(_Vector([value_48], 1))
                                    local_t2p_l327_e6eb69a503_49 = _roots.bind(_Cell(value_49))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_51 = _roots.keep(local_t2p_l327_e6eb69a503_49)
                                value_52 = value_51
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_39, value_41, value_43, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = value_54
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_56, value_58)
                        value_60 = not (value_59)
                        value_61 = value_60
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l328_670452ffce_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l328_670452ffce_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l328_670452ffce_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_65)
                    if value_66:
                        value_68 = local_t2p_l328_670452ffce_62
                        value_67 = value_68
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_69 = local_t2p_l323_ed570822ba_3.get()
                                local_t2p_l329_66e44cccec_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l329_66e44cccec_69)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_71 = local_t2p_l329_66e44cccec_69
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = "querySelector"
                                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_73,))
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_72, value_75)
                                _stmt_stack[-1].append(value_76)
                                local_t2p_l330_a7a556d2e6_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l330_a7a556d2e6_76)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_78 = local_t2p_l329_66e44cccec_69
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l330_a7a556d2e6_76
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_79, value_81)
                                _stmt_stack[-1].append(value_82)
                                local_t2p_l331_04a0b96ad3_82 = value_82
                                _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_82)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_84 = local_t2p_l331_04a0b96ad3_82
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l329_66e44cccec_69
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l330_a7a556d2e6_76
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_90 = state.global_packages_client_web_src_window_drag_reca_8f9ff36351.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("ROW_SELECTOR")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _roots.keep(_Vector([value_94], 1))
                                    local_t2p_l332_2e8e5cea2c_95 = _roots.bind(_Cell(value_95))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_97 = _roots.keep(local_t2p_l332_2e8e5cea2c_95)
                                value_98 = value_97
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_85, value_87, value_89, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = value_100
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_102, value_104)
                        value_106 = not (value_105)
                        value_107 = value_106
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_107,))
                        _stmt_stack[-1].append(value_108)
                        value_67 = value_108
                    value_109 = _roots.keep(value_67)
                _roots.operands[0].append(value_109)
                return value_109
            except (_Return, _Thrown) as _stmt_error:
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
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_110)
                return value_110
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_f1d595c6e3 = False
def fn_packages_client_web_src_window_drag_reca_f1d595c6e3(state, local_t2p_l333_c4a0bbdee7_0, local_t2p_l334_b526001ead_1, local_t2p_l335_a902c26e78_2, local_t2p_l336_38fbb941ca_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_f1d595c6e3"
    global _linked_fn_packages_client_web_src_window_drag_reca_f1d595c6e3, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_f1d595c6e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_f1d595c6e3 = True
    with state._heap.frame(state, (local_t2p_l333_c4a0bbdee7_0, local_t2p_l334_b526001ead_1, local_t2p_l335_a902c26e78_2, local_t2p_l336_38fbb941ca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l336_38fbb941ca_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l333_c4a0bbdee7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l334_b526001ead_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l336_38fbb941ca_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_packages_client_web_src_window_drag_reca_dbae628df4(state, value_6, value_8, value_10, value_15)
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

_linked_fn_packages_client_web_src_window_drag_reca_7bd136bca6 = False
def fn_packages_client_web_src_window_drag_reca_7bd136bca6(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3, local_t2p_l341_e05c5baa67_4, local_t2p_l342_b343c6b969_5):
    "Generated function: fn_packages_client_web_src_window_drag_reca_7bd136bca6"
    global _linked_fn_packages_client_web_src_window_drag_reca_7bd136bca6, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_window_drag_reca_7bd136bca6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_window_drag_reca_7bd136bca6 = True
    with state._heap.frame(state, (local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3, local_t2p_l341_e05c5baa67_4, local_t2p_l342_b343c6b969_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l338_73e917c1d2_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l342_b343c6b969_5.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("target")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_17], 1))
                        local_t2p_l343_a5205c3b57_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l343_a5205c3b57_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("movesRows")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_10, value_12, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_26)
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l337_e2a8cb9c5b_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        with _roots.heap.scope_context:
                            try:
                                value_34 = _Vector([], 0)
                                local_t2p_l344_14dfc5db96_34 = _roots.bind(_Cell(value_34))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = _roots.keep(local_t2p_l344_14dfc5db96_34)
                            value_37 = value_36
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("arm")
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_31, value_33, value_38, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_42)
                return value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_554d13a83c = False
def fn_packages_client_web_src_window_drag_reca_554d13a83c(state, local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2, local_t2p_l348_5ae7dcd2e8_3, local_t2p_l349_5e2d6d5316_4, local_t2p_l350_8dda48208b_5):
    "Generated function: fn_packages_client_web_src_window_drag_reca_554d13a83c"
    global _linked_fn_packages_client_web_src_window_drag_reca_554d13a83c, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_554d13a83c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_554d13a83c = True
    with state._heap.frame(state, (local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2, local_t2p_l348_5ae7dcd2e8_3, local_t2p_l349_5e2d6d5316_4, local_t2p_l350_8dda48208b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l345_3f7dd99a61_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l346_6915abd1f2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l350_8dda48208b_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l347_8684e3be51_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l348_5ae7dcd2e8_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l350_8dda48208b_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_packages_client_web_src_window_drag_reca_7bd136bca6(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_packages_client_web_src_window_drag_reca_1a698e3878 = False
def fn_packages_client_web_src_window_drag_reca_1a698e3878(state, local_t2p_l351_b2d5fd1391_0, local_t2p_l352_a99d0414e6_1, local_t2p_l353_e7ab0aad91_2, local_t2p_l354_3cc7795cc5_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_1a698e3878"
    global _linked_fn_packages_client_web_src_window_drag_reca_1a698e3878, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_1a698e3878:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_1a698e3878 = True
    with state._heap.frame(state, (local_t2p_l351_b2d5fd1391_0, local_t2p_l352_a99d0414e6_1, local_t2p_l353_e7ab0aad91_2, local_t2p_l354_3cc7795cc5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l352_a99d0414e6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l354_3cc7795cc5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l351_b2d5fd1391_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l354_3cc7795cc5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l354_3cc7795cc5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_packages_client_web_src_window_drag_reca_0e85af6828(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_d20f5d2c52 = False
def fn_packages_client_web_src_window_drag_reca_d20f5d2c52(state, local_t2p_l355_f589554cb5_0, local_t2p_l356_bd67c8ae33_1, local_t2p_l357_942e417ea2_2, local_t2p_l358_0a0b7adb78_3, local_t2p_l359_4d42653e51_4):
    "Generated function: fn_packages_client_web_src_window_drag_reca_d20f5d2c52"
    global _linked_fn_packages_client_web_src_window_drag_reca_d20f5d2c52, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_window_drag_reca_d20f5d2c52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_window_drag_reca_d20f5d2c52 = True
    with state._heap.frame(state, (local_t2p_l355_f589554cb5_0, local_t2p_l356_bd67c8ae33_1, local_t2p_l357_942e417ea2_2, local_t2p_l358_0a0b7adb78_3, local_t2p_l359_4d42653e51_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("packages_client_web_src_window_drag_recall_ts:8151")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("touchesRows")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_web_src_window_drag_reca_1a698e3878(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_web_src_window_drag_reca_1a698e3878, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_1a698e3878), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l359_4d42653e51_4.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l355_f589554cb5_0.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l360_0fb3d2e78f_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l360_0fb3d2e78f_23)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_25 = local_t2p_l360_0fb3d2e78f_23
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = "keys"
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_27,))
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_26, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l361_5f6d7b4964_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l361_5f6d7b4964_30)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_32 = local_t2p_l360_0fb3d2e78f_23
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l361_5f6d7b4964_30
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_33, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l362_879b73cb89_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l362_879b73cb89_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = local_t2p_l362_879b73cb89_36
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l360_0fb3d2e78f_23
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l361_5f6d7b4964_30
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = _Vector([], 0)
                                    local_t2p_l363_609a962c3d_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = _roots.keep(local_t2p_l363_609a962c3d_44)
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_39, value_41, value_43, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = value_49
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _roots.keep(_Vector([value_20, value_51], 2))
                        local_t2p_l364_986e6144f4_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = _roots.keep(local_t2p_l364_986e6144f4_52)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("touchesRows")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_16, value_18, value_56, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_c01473d12c = False
def fn_packages_client_web_src_window_drag_reca_c01473d12c(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3, local_t2p_l369_94f30f14f9_4):
    "Generated function: fn_packages_client_web_src_window_drag_reca_c01473d12c"
    global _linked_fn_packages_client_web_src_window_drag_reca_c01473d12c, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_c01473d12c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_c01473d12c = True
    with state._heap.frame(state, (local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3, local_t2p_l369_94f30f14f9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l365_dc11485d25_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l369_94f30f14f9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l366_a68c10f84e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l367_14d9630820_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l369_94f30f14f9_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_packages_client_web_src_window_drag_reca_d20f5d2c52(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_84a391c000 = False
def fn_packages_client_web_src_window_drag_reca_84a391c000(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3, local_t2p_l374_9ec5c4477e_4, local_t2p_l375_d66d67585e_5):
    "Generated function: fn_packages_client_web_src_window_drag_reca_84a391c000"
    global _linked_fn_packages_client_web_src_window_drag_reca_84a391c000, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_window_drag_reca_84a391c000:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_window_drag_reca_84a391c000 = True
    with state._heap.frame(state, (local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3, local_t2p_l374_9ec5c4477e_4, local_t2p_l375_d66d67585e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l375_d66d67585e_5.get()
                        local_t2p_l376_fb16f85676_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l376_fb16f85676_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l376_fb16f85676_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "some"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l377_3c3776ac74_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l377_3c3776ac74_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l376_fb16f85676_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l377_3c3776ac74_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l378_4cbf8bf8ea_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l378_4cbf8bf8ea_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l378_4cbf8bf8ea_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l376_fb16f85676_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l377_3c3776ac74_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = _Cell("")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(1.0)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(True)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l370_2b87c65c33_0.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            def value_35(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_packages_client_web_src_window_drag_reca_c01473d12c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_36 = capture0.get()
                                    value_37 = _Cell(value_36)
                                    return value_35(value_37)
                                return _Function(fn_packages_client_web_src_window_drag_reca_c01473d12c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_c01473d12c), (state, capture0,))
                            value_38 = _roots.keep(value_35(value_34))
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_28, value_29, value_30, value_31, value_32, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l379_bc5cb47596_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l379_bc5cb47596_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l371_6ecd3c440e_1.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        with _roots.heap.scope_context:
                            try:
                                value_57 = _Vector([], 0)
                                local_t2p_l380_2a14d53fa9_57 = _roots.bind(_Cell(value_57))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_59 = _roots.keep(local_t2p_l380_2a14d53fa9_57)
                            value_60 = value_59
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("arm")
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(True)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_54, value_56, value_61, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_65)
                return value_65
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_window_drag_reca_198c670363 = False
def fn_packages_client_web_src_window_drag_reca_198c670363(state, local_t2p_l381_1f63369ed3_0, local_t2p_l382_eec980ca0d_1, local_t2p_l383_c3ad26a57c_2, local_t2p_l384_0b8bfe78f7_3, local_t2p_l385_56d5c46ce1_4, local_t2p_l386_24bcf44e94_5):
    "Generated function: fn_packages_client_web_src_window_drag_reca_198c670363"
    global _linked_fn_packages_client_web_src_window_drag_reca_198c670363, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_198c670363:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_198c670363 = True
    with state._heap.frame(state, (local_t2p_l381_1f63369ed3_0, local_t2p_l382_eec980ca0d_1, local_t2p_l383_c3ad26a57c_2, local_t2p_l384_0b8bfe78f7_3, local_t2p_l385_56d5c46ce1_4, local_t2p_l386_24bcf44e94_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l381_1f63369ed3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l382_eec980ca0d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l386_24bcf44e94_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l383_c3ad26a57c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l384_0b8bfe78f7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l386_24bcf44e94_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_packages_client_web_src_window_drag_reca_84a391c000(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_packages_client_web_src_window_drag_reca_fd45f4abed = False
def fn_packages_client_web_src_window_drag_reca_fd45f4abed(state, local_t2p_l387_4172b1a838_0, local_t2p_l388_6f31287587_1, local_t2p_l389_3da7494dc8_2, local_t2p_l390_a7b6cdc305_3, local_t2p_l391_0a6d4143c5_4, local_t2p_l392_0156687b58_5, local_t2p_l393_684f42a4bb_6, local_t2p_l394_ee865972b1_7, local_t2p_l395_a63f6b0a08_8, local_t2p_l396_9ca710b6bd_9):
    "Generated function: fn_packages_client_web_src_window_drag_reca_fd45f4abed"
    global _linked_fn_packages_client_web_src_window_drag_reca_fd45f4abed, unit_3d0c4d3b503e, unit_5f09182f196e, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_fd45f4abed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.packages.client.web.src.window_drag import regions_ab5c4fc5c5 as unit_5f09182f196e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_fd45f4abed = True
    with state._heap.frame(state, (local_t2p_l387_4172b1a838_0, local_t2p_l388_6f31287587_1, local_t2p_l389_3da7494dc8_2, local_t2p_l390_a7b6cdc305_3, local_t2p_l391_0a6d4143c5_4, local_t2p_l392_0156687b58_5, local_t2p_l393_684f42a4bb_6, local_t2p_l394_ee865972b1_7, local_t2p_l395_a63f6b0a08_8, local_t2p_l396_9ca710b6bd_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_11 = True
                            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_11,))
                            local_t2p_l397_42544d1d8d_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l397_42544d1d8d_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l390_a7b6cdc305_3.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l397_42544d1d8d_12
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_15, value_17)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_19 = local_t2p_l397_42544d1d8d_12
                        value_20 = value_19
                    value_21 = _roots.keep(value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l393_684f42a4bb_6.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l398_6356d2a8f4_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l398_6356d2a8f4_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l398_6356d2a8f4_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "disconnect"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l399_3667e9a70a_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l399_3667e9a70a_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_33 = local_t2p_l398_6356d2a8f4_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l399_3667e9a70a_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l400_502dc902b0_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l400_502dc902b0_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l400_502dc902b0_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l398_6356d2a8f4_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l399_3667e9a70a_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        try:
                            value_45 = _Vector([], 0)
                            local_t2p_l401_708029a851_45 = _roots.bind(_Cell(value_45))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l401_708029a851_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_40, value_42, value_44, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
            except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = state.global_packages_client_web_src_window_drag_reca_2bcffdbe4e.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("MOTION_EVENTS")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l402_f15f260e94_57 = _roots.bind(_Cell(value_57))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_59 = local_t2p_l402_f15f260e94_57.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(0.0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_60, value_61)
                        local_t2p_l403_6b35d8057f_62 = value_62
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_66 = local_t2p_l403_6b35d8057f_62
                                            value_67 = value_66 >= 0.0
                                            value_68 = value_67
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_68:
                                            break
                                        try:
                                            def value_69():
                                                nonlocal local_t2p_l403_6b35d8057f_62
                                                _stmt_stack.append([])
                                                try:
                                                    value_70 = local_t2p_l402_f15f260e94_57.get()
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = local_t2p_l403_6b35d8057f_62
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_71, value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = _Cell(value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_75)
                                                    local_t2p_l404_5f22ac6c13_76 = value_76
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                        with _roots.heap.statement_context:
                                                            value_78 = local_t2p_l387_4172b1a838_0.get()
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = _Cell(value_78)
                                                            _stmt_stack[-1].append(value_79)
                                                            value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                                                            _stmt_stack[-1].append(value_80)
                                                            local_t2p_l405_1e5446f27f_80 = value_80
                                                            _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_80)
                                                        with _roots.heap.statement_context:
                                                            value_82 = local_t2p_l405_1e5446f27f_80
                                                            value_83 = _Cell(value_82)
                                                            _stmt_stack[-1].append(value_83)
                                                            value_84 = "removeEventListener"
                                                            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_84,))
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_83, value_86)
                                                            _stmt_stack[-1].append(value_87)
                                                            local_t2p_l406_d8306e591d_87 = value_87
                                                            _roots.scopes[-1].append(local_t2p_l406_d8306e591d_87)
                                                        with _roots.heap.statement_context:
                                                            value_89 = local_t2p_l405_1e5446f27f_80
                                                            value_90 = _Cell(value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = local_t2p_l406_d8306e591d_87
                                                            value_92 = _Cell(value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_90, value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            local_t2p_l407_abe4c55afc_93 = value_93
                                                            _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_93)
                                                        value_95 = local_t2p_l407_abe4c55afc_93
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = local_t2p_l405_1e5446f27f_80
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = local_t2p_l406_d8306e591d_87
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_101 = local_t2p_l404_5f22ac6c13_76
                                                                value_102 = value_101
                                                                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_102,))
                                                                _stmt_stack[-1].append(value_103)
                                                                value_104 = _Cell(value_103)
                                                                _stmt_stack[-1].append(value_104)
                                                                value_105 = local_t2p_l392_0156687b58_5.get()
                                                                _stmt_stack[-1].append(value_105)
                                                                value_106 = _Cell(value_105)
                                                                _stmt_stack[-1].append(value_106)
                                                                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                                                                _stmt_stack[-1].append(value_107)
                                                                value_108 = _Cell(value_107)
                                                                _stmt_stack[-1].append(value_108)
                                                                value_109 = True
                                                                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_109,))
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = _Cell(value_110)
                                                                _stmt_stack[-1].append(value_111)
                                                                value_112 = _roots.keep(_Vector([value_104, value_108, value_111], 3))
                                                                local_t2p_l408_0278637f05_112 = _roots.bind(_Cell(value_112))
                                                            value_114 = _roots.keep(local_t2p_l408_0278637f05_112)
                                                            value_115 = value_114
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_96, value_98, value_100, value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = value_117
                                            value_69()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_119():
                                                nonlocal local_t2p_l403_6b35d8057f_62
                                                _stmt_stack.append([])
                                                try:
                                                    value_120 = local_t2p_l402_f15f260e94_57.get()
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = local_t2p_l403_6b35d8057f_62
                                                    value_123 = value_122 + 1.0
                                                    value_124 = _Cell(value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_121, value_124)
                                                    local_t2p_l403_6b35d8057f_62 = value_125
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_119()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_65:
                                if value_65.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l409_9f61996219_125 = _roots.bind(_Cell(value_65.value))
                                        with _roots.heap.statement_context:
                                            value_127 = None
                                            try:
                                                try:
                                                    def value_129():
                                                        nonlocal local_t2p_l403_6b35d8057f_62
                                                        with _roots.heap.statement_context:
                                                            value_130 = local_t2p_l402_f15f260e94_57.get()
                                                            _stmt_stack[-1].append(value_130)
                                                            value_131 = _Cell(value_130)
                                                            _stmt_stack[-1].append(value_131)
                                                            value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_131)
                                                    value_129()
                                                except _Thrown as value_128:
                                                    if value_128.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l410_988862de5b_132 = _roots.bind(_Cell(value_128.value))
                                                    else:
                                                        raise
                                            except BaseException as value_128:
                                                value_127 = value_128
                                            if not isinstance(value_127, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_127):
                                                        pass
                                                except BaseException as value_128:
                                                    value_127 = value_128
                                            if value_127 is not None:
                                                raise value_127
                                        _stmt_stack.append([])
                                        try:
                                            value_134 = local_t2p_l409_9f61996219_125.get()
                                            _stmt_stack[-1].append(value_134)
                                            raise _Thrown("_exception_1aae260824799b", value_134, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_65:
                            value_64 = value_65
                        if not isinstance(value_64, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_64):
                                    _stmt_stack.append([])
                                    try:
                                        value_135 = local_t2p_l402_f15f260e94_57.get()
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_136)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_65:
                                value_64 = value_65
                        if value_64 is not None:
                            raise value_64
            _stmt_stack.append([])
            try:
                value_138 = local_t2p_l391_0a6d4143c5_4.get()
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("undefined")
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(True)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_142, value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_141, value_145)
                value_147 = not (value_146)
                value_148 = value_147
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_148,))
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_150)
                if value_151:
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l391_0a6d4143c5_4.get()
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        with _roots.heap.scope_context:
                            try:
                                value_158 = _Vector([], 0)
                                local_t2p_l411_d1da75cbbd_158 = _roots.bind(_Cell(value_158))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_160 = _roots.keep(local_t2p_l411_d1da75cbbd_158)
                            value_161 = value_160
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell("cancelPending")
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(True)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_155, value_157, value_162, value_163, value_164)
                        _stmt_stack[-1].append(value_165)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_166 = local_t2p_l389_3da7494dc8_2.get()
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167)
                                _stmt_stack[-1].append(value_168)
                                local_t2p_l412_d6f2a82f83_168 = value_168
                                _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_168)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_170 = local_t2p_l412_d6f2a82f83_168
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = "values"
                                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_172,))
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_171, value_174)
                                _stmt_stack[-1].append(value_175)
                                local_t2p_l413_db0194291d_175 = value_175
                                _roots.scopes[-1].append(local_t2p_l413_db0194291d_175)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_177 = local_t2p_l412_d6f2a82f83_168
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = local_t2p_l413_db0194291d_175
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_178, value_180)
                                _stmt_stack[-1].append(value_181)
                                local_t2p_l414_2e85eb511f_181 = value_181
                                _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_181)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = local_t2p_l414_2e85eb511f_181
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l412_d6f2a82f83_168
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = local_t2p_l413_db0194291d_175
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            with _roots.heap.scope_context:
                                try:
                                    value_189 = _Vector([], 0)
                                    local_t2p_l415_301f0c8f2d_189 = _roots.bind(_Cell(value_189))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_191 = _roots.keep(local_t2p_l415_301f0c8f2d_189)
                                value_192 = value_191
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_184, value_186, value_188, value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = value_194
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_196)
                        _stmt_stack[-1].append(value_197)
                        local_t2p_l416_80449e707c_197 = _roots.bind(_Cell(value_197))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_199 = local_t2p_l416_80449e707c_197.get()
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(0.0)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_200, value_201)
                        local_t2p_l417_d86c330bbb_202 = value_202
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_204 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_206 = local_t2p_l417_d86c330bbb_202
                                            value_207 = value_206 >= 0.0
                                            value_208 = value_207
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_208:
                                            break
                                        try:
                                            def value_209():
                                                nonlocal local_t2p_l417_d86c330bbb_202
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_210 = local_t2p_l416_80449e707c_197.get()
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = local_t2p_l417_d86c330bbb_202
                                                        value_213 = _Cell(value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_211, value_213)
                                                        _stmt_stack[-1].append(value_214)
                                                        local_t2p_l418_86f5d81ddc_214 = value_214
                                                        _roots.scopes[-1].append(local_t2p_l418_86f5d81ddc_214)
                                                    with _roots.heap.statement_context:
                                                        value_216 = local_t2p_l418_86f5d81ddc_214
                                                        value_217 = _Cell(value_216)
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = _Cell(value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_220 = _Vector([], 0)
                                                                local_t2p_l419_2e543eb58d_220 = _roots.bind(_Cell(value_220))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_222 = _roots.keep(local_t2p_l419_2e543eb58d_220)
                                                            value_223 = value_222
                                                        value_224 = _Cell(value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = _Cell("dispose")
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = _Cell(True)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_217, value_219, value_224, value_225, value_226)
                                                        _stmt_stack[-1].append(value_227)
                                            value_209()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_228():
                                                nonlocal local_t2p_l417_d86c330bbb_202
                                                _stmt_stack.append([])
                                                try:
                                                    value_229 = local_t2p_l416_80449e707c_197.get()
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = _Cell(value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = local_t2p_l417_d86c330bbb_202
                                                    value_232 = value_231 + 1.0
                                                    value_233 = _Cell(value_232)
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_230, value_233)
                                                    local_t2p_l417_d86c330bbb_202 = value_234
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_228()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_205:
                                if value_205.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l420_2323411c5e_234 = _roots.bind(_Cell(value_205.value))
                                        with _roots.heap.statement_context:
                                            value_236 = None
                                            try:
                                                try:
                                                    def value_238():
                                                        nonlocal local_t2p_l417_d86c330bbb_202
                                                        with _roots.heap.statement_context:
                                                            value_239 = local_t2p_l416_80449e707c_197.get()
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = _Cell(value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_240)
                                                    value_238()
                                                except _Thrown as value_237:
                                                    if value_237.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l421_8683cd7679_241 = _roots.bind(_Cell(value_237.value))
                                                    else:
                                                        raise
                                            except BaseException as value_237:
                                                value_236 = value_237
                                            if not isinstance(value_236, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_236):
                                                        pass
                                                except BaseException as value_237:
                                                    value_236 = value_237
                                            if value_236 is not None:
                                                raise value_236
                                        _stmt_stack.append([])
                                        try:
                                            value_243 = local_t2p_l420_2323411c5e_234.get()
                                            _stmt_stack[-1].append(value_243)
                                            raise _Thrown("_exception_1aae260824799b", value_243, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_205:
                            value_204 = value_205
                        if not isinstance(value_204, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_204):
                                    _stmt_stack.append([])
                                    try:
                                        value_244 = local_t2p_l416_80449e707c_197.get()
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = _Cell(value_244)
                                        _stmt_stack[-1].append(value_245)
                                        value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_245)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_205:
                                value_204 = value_205
                        if value_204 is not None:
                            raise value_204
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_247 = local_t2p_l389_3da7494dc8_2.get()
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                        _stmt_stack[-1].append(value_249)
                        local_t2p_l422_e0d8907585_249 = value_249
                        _roots.scopes[-1].append(local_t2p_l422_e0d8907585_249)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_251 = local_t2p_l422_e0d8907585_249
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = "clear"
                        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_253,))
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_252, value_255)
                        _stmt_stack[-1].append(value_256)
                        local_t2p_l423_fc274b76e1_256 = value_256
                        _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_256)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_258 = local_t2p_l422_e0d8907585_249
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = local_t2p_l423_fc274b76e1_256
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_259, value_261)
                        _stmt_stack[-1].append(value_262)
                        local_t2p_l424_7b20a309d4_262 = value_262
                        _roots.scopes[-1].append(local_t2p_l424_7b20a309d4_262)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_264 = local_t2p_l424_7b20a309d4_262
                    value_265 = _Cell(value_264)
                    _stmt_stack[-1].append(value_265)
                    value_266 = local_t2p_l422_e0d8907585_249
                    value_267 = _Cell(value_266)
                    _stmt_stack[-1].append(value_267)
                    value_268 = local_t2p_l423_fc274b76e1_256
                    value_269 = _Cell(value_268)
                    _stmt_stack[-1].append(value_269)
                    with _roots.heap.scope_context:
                        try:
                            value_270 = _Vector([], 0)
                            local_t2p_l425_ecf64a3b95_270 = _roots.bind(_Cell(value_270))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_272 = _roots.keep(local_t2p_l425_ecf64a3b95_270)
                        value_273 = value_272
                    value_274 = _Cell(value_273)
                    _stmt_stack[-1].append(value_274)
                    value_275 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_265, value_267, value_269, value_274)
                    _stmt_stack[-1].append(value_275)
                    value_276 = value_275
            except (_Return, _Thrown) as _stmt_error:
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
                        value_277 = local_t2p_l388_6f31287587_1.get()
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_278)
                        _stmt_stack[-1].append(value_279)
                        local_t2p_l426_7af04a8f4d_279 = value_279
                        _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_279)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_281 = local_t2p_l426_7af04a8f4d_279
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = "clear"
                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_283,))
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_282, value_285)
                        _stmt_stack[-1].append(value_286)
                        local_t2p_l427_7597dba74e_286 = value_286
                        _roots.scopes[-1].append(local_t2p_l427_7597dba74e_286)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_288 = local_t2p_l426_7af04a8f4d_279
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = local_t2p_l427_7597dba74e_286
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_289, value_291)
                        _stmt_stack[-1].append(value_292)
                        local_t2p_l428_bb839307d8_292 = value_292
                        _roots.scopes[-1].append(local_t2p_l428_bb839307d8_292)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_294 = local_t2p_l428_bb839307d8_292
                    value_295 = _Cell(value_294)
                    _stmt_stack[-1].append(value_295)
                    value_296 = local_t2p_l426_7af04a8f4d_279
                    value_297 = _Cell(value_296)
                    _stmt_stack[-1].append(value_297)
                    value_298 = local_t2p_l427_7597dba74e_286
                    value_299 = _Cell(value_298)
                    _stmt_stack[-1].append(value_299)
                    with _roots.heap.scope_context:
                        try:
                            value_300 = _Vector([], 0)
                            local_t2p_l429_566fb868c4_300 = _roots.bind(_Cell(value_300))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_302 = _roots.keep(local_t2p_l429_566fb868c4_300)
                        value_303 = value_302
                    value_304 = _Cell(value_303)
                    _stmt_stack[-1].append(value_304)
                    value_305 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_295, value_297, value_299, value_304)
                    _stmt_stack[-1].append(value_305)
                    value_306 = value_305
            except (_Return, _Thrown) as _stmt_error:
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
                        value_307 = local_t2p_l387_4172b1a838_0.get()
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("body")
                        _stmt_stack[-1].append(value_311)
                        value_312 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_310, value_311)
                        _stmt_stack[-1].append(value_312)
                        local_t2p_l430_688a88d892_312 = value_312
                        _roots.scopes[-1].append(local_t2p_l430_688a88d892_312)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_314 = local_t2p_l430_688a88d892_312
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = "removeAttribute"
                        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_316,))
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_315, value_318)
                        _stmt_stack[-1].append(value_319)
                        local_t2p_l431_a3c7a6ae7b_319 = value_319
                        _roots.scopes[-1].append(local_t2p_l431_a3c7a6ae7b_319)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_321 = local_t2p_l430_688a88d892_312
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = local_t2p_l431_a3c7a6ae7b_319
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_322, value_324)
                        _stmt_stack[-1].append(value_325)
                        local_t2p_l432_a407c87dff_325 = value_325
                        _roots.scopes[-1].append(local_t2p_l432_a407c87dff_325)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_327 = local_t2p_l432_a407c87dff_325
                    value_328 = _Cell(value_327)
                    _stmt_stack[-1].append(value_328)
                    value_329 = local_t2p_l430_688a88d892_312
                    value_330 = _Cell(value_329)
                    _stmt_stack[-1].append(value_330)
                    value_331 = local_t2p_l431_a3c7a6ae7b_319
                    value_332 = _Cell(value_331)
                    _stmt_stack[-1].append(value_332)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_333 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1.get()
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = _Cell("RECALL_MARK")
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell("RECALL_MARK")
                            _stmt_stack[-1].append(value_336)
                            value_337 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_334, value_335, value_336)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell(value_337)
                            _stmt_stack[-1].append(value_338)
                            value_339 = _roots.keep(_Vector([value_338], 1))
                            local_t2p_l433_9754cc4ce1_339 = _roots.bind(_Cell(value_339))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_341 = _roots.keep(local_t2p_l433_9754cc4ce1_339)
                        value_342 = value_341
                    value_343 = _Cell(value_342)
                    _stmt_stack[-1].append(value_343)
                    value_344 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_328, value_330, value_332, value_343)
                    _stmt_stack[-1].append(value_344)
                    value_345 = value_344
            except (_Return, _Thrown) as _stmt_error:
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
                value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_346)
                raise _Return(value_346)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_packages_client_web_src_window_drag_reca_fb2adf0bb7(state, local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l437_889804e607_3, local_t2p_l438_aa2616c465_4, local_t2p_l439_3c123da189_5, local_t2p_l440_8d797c0d3a_6, local_t2p_l441_8510a59661_7, local_t2p_l442_981916214f_8, local_t2p_l443_7cdff1acde_9, local_t2p_l444_0c7325cf67_10):
    "Generated function: fn_packages_client_web_src_window_drag_reca_fb2adf0bb7"
    with state._heap.frame(state, (local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l437_889804e607_3, local_t2p_l438_aa2616c465_4, local_t2p_l439_3c123da189_5, local_t2p_l440_8d797c0d3a_6, local_t2p_l441_8510a59661_7, local_t2p_l442_981916214f_8, local_t2p_l443_7cdff1acde_9, local_t2p_l444_0c7325cf67_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l434_82ee72bd7a_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l435_db9aa165d2_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l436_f9299e6a57_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l437_889804e607_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l438_aa2616c465_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l439_3c123da189_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l440_8d797c0d3a_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l444_0c7325cf67_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l441_8510a59661_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l442_981916214f_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_packages_client_web_src_window_drag_reca_fd45f4abed(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_8ba55b1992 = False
def fn_packages_client_web_src_window_drag_reca_8ba55b1992(state, local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, local_t2p_l447_55e12650b7_2, local_t2p_l448_5962b1b3fa_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_8ba55b1992"
    global _linked_fn_packages_client_web_src_window_drag_reca_8ba55b1992, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_8ba55b1992:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_8ba55b1992 = True
    with state._heap.frame(state, (local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, local_t2p_l447_55e12650b7_2, local_t2p_l448_5962b1b3fa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("cancelAnimationFrame")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l445_8af2c7bced_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l449_a4336b834a_15 = _roots.bind(_Cell(value_15))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l449_a4336b834a_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("cancelAnimationFrame")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_8, value_10, value_19, value_20, value_21)
                _stmt_stack[-1].append(value_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_23)
                return value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_window_drag_reca_73dcfe643c(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, local_t2p_l452_bb5b1c697e_2, local_t2p_l453_89415d9cf4_3, local_t2p_l454_5c168e2a85_4):
    "Generated function: fn_packages_client_web_src_window_drag_reca_73dcfe643c"
    with state._heap.frame(state, (local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, local_t2p_l452_bb5b1c697e_2, local_t2p_l453_89415d9cf4_3, local_t2p_l454_5c168e2a85_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l450_ac16e4845a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l454_5c168e2a85_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l451_be64301109_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l452_bb5b1c697e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_packages_client_web_src_window_drag_reca_8ba55b1992(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_9bf819e051 = False
def fn_packages_client_web_src_window_drag_reca_9bf819e051(state, local_t2p_l455_0676711305_0, local_t2p_l456_b9221b7e47_1, local_t2p_l457_5c93c63624_2):
    "Generated function: fn_packages_client_web_src_window_drag_reca_9bf819e051"
    global _linked_fn_packages_client_web_src_window_drag_reca_9bf819e051, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_reca_9bf819e051:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_reca_9bf819e051 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l455_0676711305_0, local_t2p_l456_b9221b7e47_1, local_t2p_l457_5c93c63624_2, _leaf_result))

def fn_packages_client_web_src_window_drag_reca_095833adb7(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_095833adb7"
    with state._heap.frame(state, (local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l461_2459c399db_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l458_738c2d6f83_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l459_f025a8fe43_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_packages_client_web_src_window_drag_reca_9bf819e051(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_b9c474b8a4 = False
def fn_packages_client_web_src_window_drag_reca_b9c474b8a4(state, local_t2p_l462_8dbc4a143e_0, local_t2p_l463_04970c883d_1, local_t2p_l464_06b95a23fa_2, local_t2p_l465_674f3ec0aa_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_b9c474b8a4"
    global _linked_fn_packages_client_web_src_window_drag_reca_b9c474b8a4, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_window_drag_reca_b9c474b8a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_window_drag_reca_b9c474b8a4 = True
    with state._heap.frame(state, (local_t2p_l462_8dbc4a143e_0, local_t2p_l463_04970c883d_1, local_t2p_l464_06b95a23fa_2, local_t2p_l465_674f3ec0aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l462_8dbc4a143e_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l466_b2a921a891_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l466_b2a921a891_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l466_b2a921a891_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "disconnect"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l467_77efe3b9a4_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l467_77efe3b9a4_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l466_b2a921a891_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l467_77efe3b9a4_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l468_2160f67ed6_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l468_2160f67ed6_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l468_2160f67ed6_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l466_b2a921a891_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l467_77efe3b9a4_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l469_aa49a37ac2_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l469_aa49a37ac2_28)
                        value_31 = value_30
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = value_33
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_web_src_window_drag_reca_3abf869e7f(state, local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3, local_t2p_l474_1c07885d0b_4):
    "Generated function: fn_packages_client_web_src_window_drag_reca_3abf869e7f"
    with state._heap.frame(state, (local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3, local_t2p_l474_1c07885d0b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l470_0dc2b312c2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l474_1c07885d0b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l471_c83676c4ec_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l472_0e053d156a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_packages_client_web_src_window_drag_reca_b9c474b8a4(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_8cad78baf2 = False
def fn_packages_client_web_src_window_drag_reca_8cad78baf2(state, local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1, local_t2p_l477_c38470c0d3_2, local_t2p_l478_ae37251f97_3):
    "Generated function: fn_packages_client_web_src_window_drag_reca_8cad78baf2"
    global _linked_fn_packages_client_web_src_window_drag_reca_8cad78baf2, unit_8bbb157562b1
    if not _linked_fn_packages_client_web_src_window_drag_reca_8cad78baf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_web_src_window_drag_reca_8cad78baf2 = True
    with state._heap.frame(state, (local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1, local_t2p_l477_c38470c0d3_2, local_t2p_l478_ae37251f97_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l476_ffeb3cef7b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l478_ae37251f97_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l475_7e914a0058_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l478_ae37251f97_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_packages_client_web_src_window_drag_reca_d288c53825(state, value_6, value_8, value_10, value_15)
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

def fn_packages_client_web_src_window_drag_reca_15d0e0a2fb(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_15d0e0a2fb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_window_drag_reca_043540c8af = False
def fn_packages_client_web_src_window_drag_reca_043540c8af(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_043540c8af"
    global _linked_fn_packages_client_web_src_window_drag_reca_043540c8af, unit_c5fed1039dd5
    if not _linked_fn_packages_client_web_src_window_drag_reca_043540c8af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_web_src_window_drag_reca_043540c8af = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_web_src_window_drag_recall_ts:3172")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("installWindowDragRecall")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_web_src_window_drag_reca_8cad78baf2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_packages_client_web_src_window_drag_reca_8cad78baf2, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_8cad78baf2), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_9cc2f5ef72 = False
def fn_packages_client_web_src_window_drag_reca_9cc2f5ef72(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_reca_9cc2f5ef72"
    global _linked_fn_packages_client_web_src_window_drag_reca_9cc2f5ef72, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_9cc2f5ef72:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_9cc2f5ef72 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_reca_7299ff61d2(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_web_src_window_drag_reca_7299ff61d2, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_7299ff61d2), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_reca_dadd93e29c(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_web_src_window_drag_reca_dadd93e29c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_dadd93e29c), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_reca_92977b8591(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_web_src_window_drag_reca_92977b8591, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_92977b8591), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_web_src_window_drag_reca_a0963dd5e9(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_web_src_window_drag_reca_a0963dd5e9, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_reca_a0963dd5e9), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packages/client/web/src/window-drag/recall.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_f966d4fc2d = False
def fn_packages_client_web_src_window_drag_reca_f966d4fc2d(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_f966d4fc2d"
    global _linked_fn_packages_client_web_src_window_drag_reca_f966d4fc2d, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_f966d4fc2d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_f966d4fc2d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ROW_SELECTOR")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_c560bdc085 = False
def fn_packages_client_web_src_window_drag_reca_c560bdc085(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_c560bdc085"
    global _linked_fn_packages_client_web_src_window_drag_reca_c560bdc085, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_c560bdc085:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_c560bdc085 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("GRACE_FRAMES")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_5a3dec5bf8 = False
def fn_packages_client_web_src_window_drag_reca_5a3dec5bf8(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_5a3dec5bf8"
    global _linked_fn_packages_client_web_src_window_drag_reca_5a3dec5bf8, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_5a3dec5bf8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_5a3dec5bf8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("MOTION_EVENTS")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_window_drag_reca_c722077cb4 = False
def fn_packages_client_web_src_window_drag_reca_c722077cb4(state):
    "Generated function: fn_packages_client_web_src_window_drag_reca_c722077cb4"
    global _linked_fn_packages_client_web_src_window_drag_reca_c722077cb4, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_reca_c722077cb4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_reca_c722077cb4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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

def fn_packages_client_web_src_window_drag_reca_672a85a65b(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_reca_672a85a65b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_web_src_window_drag_reca_9cc2f5ef72(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
