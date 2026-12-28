# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_enhanceAcce_41366f7563 = False
def fn_vendor_cordis_src_reflect_ts_enhanceAcce_41366f7563(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_enhanceAcce_41366f7563"
    global _linked_fn_vendor_cordis_src_reflect_ts_enhanceAcce_41366f7563, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_enhanceAcce_41366f7563:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_enhanceAcce_41366f7563 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("error")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l5_b0cb50bf84_7 = value_7
                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("lines")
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
                value_13 = local_t2p_l5_b0cb50bf84_7
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Error")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("message")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_23], 1))
                        local_t2p_l7_cf2c831fd4_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l7_cf2c831fd4_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsConstruct_92419____48d17ca086(state, value_18, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l6_67104717c4_11
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l5_b0cb50bf84_7
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("stack")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l8_73d7c64049_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l8_73d7c64049_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l8_73d7c64049_39
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = "split"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_42, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l9_48b1474cb7_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l8_73d7c64049_39
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l9_48b1474cb7_46
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_49, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l10_bfb1783f2d_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = local_t2p_l10_bfb1783f2d_52
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l8_73d7c64049_39
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l9_48b1474cb7_46
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    with _roots.heap.scope_context:
                        try:
                            value_60 = "\n"
                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_60,))
                            value_62 = _Cell(value_61)
                            value_63 = _Vector([value_62], 1)
                            local_t2p_l11_3de17e38ad_63 = _roots.bind(_Cell(value_63))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l11_3de17e38ad_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_55, value_57, value_59, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_72 = local_t2p_l6_67104717c4_11
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l12_ce5cecb714_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l12_ce5cecb714_74
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = "splice"
                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_78,))
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_77, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l13_7c5e0b83ce_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l12_ce5cecb714_74
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l13_7c5e0b83ce_81
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_84, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l14_1e0578a88a_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = local_t2p_l14_1e0578a88a_87
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l12_ce5cecb714_74
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l13_7c5e0b83ce_81
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_95 = 0.0
                            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_95,))
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = 3.0
                            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_98,))
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = "Error: "
                            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_101,))
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l5_b0cb50bf84_7
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell("message")
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_107, value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = ""
                            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_113,))
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_112, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_103, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _roots.keep(_Vector([value_97, value_100, value_119], 3))
                            local_t2p_l15_c11a0aeb31_120 = _roots.bind(_Cell(value_120))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_122 = _roots.keep(local_t2p_l15_c11a0aeb31_120)
                        value_123 = value_122
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_90, value_92, value_94, value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = value_125
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_127 = local_t2p_l5_b0cb50bf84_7
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l16_0ee134e0ea_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_129)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_131 = "stack"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_131,))
                        local_t2p_l17_abcbcd630c_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_132)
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
                                    value_134 = local_t2p_l6_67104717c4_11
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                                    _stmt_stack[-1].append(value_136)
                                    local_t2p_l18_8601e4b9fd_136 = value_136
                                    _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_136)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_138 = local_t2p_l18_8601e4b9fd_136
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = "join"
                                    value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_140,))
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_139, value_142)
                                    _stmt_stack[-1].append(value_143)
                                    local_t2p_l19_4c1a73dcb3_143 = value_143
                                    _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_143)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_145 = local_t2p_l18_8601e4b9fd_136
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = local_t2p_l19_4c1a73dcb3_143
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_146, value_148)
                                    _stmt_stack[-1].append(value_149)
                                    local_t2p_l20_414de710bd_149 = value_149
                                    _roots.scopes[-1].append(local_t2p_l20_414de710bd_149)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_151 = local_t2p_l20_414de710bd_149
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = local_t2p_l18_8601e4b9fd_136
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = local_t2p_l19_4c1a73dcb3_143
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                with _roots.heap.scope_context:
                                    try:
                                        value_157 = "\n"
                                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_157,))
                                        value_159 = _Cell(value_158)
                                        value_160 = _Vector([value_159], 1)
                                        local_t2p_l21_5df930dc86_160 = _roots.bind(_Cell(value_160))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_162 = _roots.keep(local_t2p_l21_5df930dc86_160)
                                    value_163 = value_162
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_152, value_154, value_156, value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = value_165
                            local_t2p_l22_ac72df1520_166 = value_166
                            _roots.scopes[-1].append(local_t2p_l22_ac72df1520_166)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_168 = local_t2p_l16_0ee134e0ea_129
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = local_t2p_l17_abcbcd630c_132
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = local_t2p_l22_ac72df1520_166
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = _Cell(True)
                            _stmt_stack[-1].append(value_174)
                            value_175 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_169, value_171, value_173, value_174)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_176 = local_t2p_l22_ac72df1520_166
                        value_177 = value_176
                    value_178 = _roots.keep(value_177)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_179 = local_t2p_l5_b0cb50bf84_7
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180)
                _stmt_stack[-1].append(value_181)
                _roots.operands[0].append(value_181)
                return value_181
            except (_Return, _Thrown) as _stmt_error:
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
                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_182)
                return value_182
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_2212b7d80c = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_86_2212b7d80c(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4, local_t2p_l125_dfc203f750_5, local_t2p_l126_a538c967b7_6, local_t2p_l127_ca7e0756c7_7, local_t2p_l128_3a025aedb1_8):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_86_2212b7d80c"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_2212b7d80c, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_2212b7d80c:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_2212b7d80c = True
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4, local_t2p_l125_dfc203f750_5, local_t2p_l126_a538c967b7_6, local_t2p_l127_ca7e0756c7_7, local_t2p_l128_3a025aedb1_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l121_e79894b9e9_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l122_6062ad4e09_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l123_b768544202_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l124_90f030d837_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l128_3a025aedb1_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l125_dfc203f750_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l126_a538c967b7_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_fn_8628_231768bdd5(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__e772e40e86 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__e772e40e86(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l274_814c01004e_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__e772e40e86"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__e772e40e86, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__e772e40e86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__e772e40e86 = True
    with state._heap.frame(state, (local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l274_814c01004e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l274_814c01004e_3.get()
                        local_t2p_l275_13f950b6f8_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l275_13f950b6f8_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_1aae260824799b(value_7, value_8)
                    if value_9:
                        value_11 = True
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_10 = value_12
                    else:
                        value_13 = local_t2p_l275_13f950b6f8_5
                        value_10 = value_13
                    value_14 = _roots.keep(value_10)
                local_t2p_l276_55f02fefb6_14 = value_14
                _roots.scopes[-1].append(local_t2p_l276_55f02fefb6_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("key")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l277_0aa4415d08_18 = value_18
                _roots.scopes[-1].append(local_t2p_l277_0aa4415d08_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("impl")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l278_ed361bf816_22 = value_22
                _roots.scopes[-1].append(local_t2p_l278_ed361bf816_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l277_0aa4415d08_18
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l272_de3e04135b_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("ctx")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("symbols")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("symbols")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_32, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("isolate")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_30, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l273_599ca134c8_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_41, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l278_ed361bf816_22
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l277_0aa4415d08_18
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l279_6d31a1df08_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l279_6d31a1df08_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = local_t2p_l279_6d31a1df08_51
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_54)
                    if value_55:
                        value_57 = local_t2p_l272_de3e04135b_1.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("store")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l277_0aa4415d08_18
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_61, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_56 = value_66
                    else:
                        value_67 = local_t2p_l279_6d31a1df08_51
                        value_56 = value_67
                    value_68 = _roots.keep(value_56)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l278_ed361bf816_22
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_74)
                value_76 = not (value_75)
                value_77 = value_76
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_77,))
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_79)
                if value_80:
                    try:
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_81)
                        return value_81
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
                    try:
                        value_82 = local_t2p_l276_55f02fefb6_14
                        local_t2p_l280_ccb2842d97_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l280_ccb2842d97_82)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = local_t2p_l280_ccb2842d97_82
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_85)
                    if value_86:
                        value_88 = local_t2p_l278_ed361bf816_22
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("ctx")
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_91, value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("fiber")
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_94, value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell("state")
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_97, value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = 2.0
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_101,))
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_100, value_103)
                        value_105 = not (value_104)
                        value_106 = value_105
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_106,))
                        _stmt_stack[-1].append(value_107)
                        value_87 = value_107
                    else:
                        value_108 = local_t2p_l280_ccb2842d97_82
                        value_87 = value_108
                    value_109 = _roots.keep(value_87)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_110)
                if value_111:
                    try:
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_112)
                        return value_112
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
                value_113 = local_t2p_l278_ed361bf816_22
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114)
                _stmt_stack[-1].append(value_115)
                _roots.operands[0].append(value_115)
                return value_115
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_1976c5bee6 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_11_1976c5bee6(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_11_1976c5bee6"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_1976c5bee6, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_1976c5bee6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_11_1976c5bee6 = True
    with state._heap.frame(state, (local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l281_864fd093f5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l282_eccd916f33_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l283_a60f7df81f_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l283_a60f7df81f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_vendor_cordis_src_reflect_ts_t2p_method__e772e40e86(state, value_5, value_7, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_83732fa3eb = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_83732fa3eb(state, local_t2p_l321_fbd27d887b_0, local_t2p_l322_de35ee4485_1, local_t2p_l323_ed570822ba_2, local_t2p_l324_b4cf9a5979_3, local_t2p_l325_70cef00322_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_83732fa3eb"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_83732fa3eb, unit_238e0cd6cc14, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_83732fa3eb:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_e as unit_238e0cd6cc14
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_83732fa3eb = True
    with state._heap.frame(state, (local_t2p_l321_fbd27d887b_0, local_t2p_l322_de35ee4485_1, local_t2p_l323_ed570822ba_2, local_t2p_l324_b4cf9a5979_3, local_t2p_l325_70cef00322_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l325_70cef00322_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l325_70cef00322_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l321_fbd27d887b_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l322_de35ee4485_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l323_ed570822ba_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l324_b4cf9a5979_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_async_1_f4392ace8d(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_1aae260824799b(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _storage._copy_1aae260824799b(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture3.get()
                        value_30 = _Cell(value_29)
                        return value_20(value_23, value_26, value_28, value_30)
                    return _Function(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_async_1_f4392ace8d, invoke, clone, state._function_code(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_async_1_f4392ace8d), (state, capture0, capture1, capture2, capture3,))
                value_31 = _roots.keep(value_20(value_13, value_15, value_17, value_19))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_7, value_11, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_bd33647d4b = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_bd33647d4b(state, local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, local_t2p_l609_8eb6f84026_3, local_t2p_l610_8fcb7e5587_4, local_t2p_l611_023b6f0a0f_5, local_t2p_l612_762577214f_6, local_t2p_l613_d8b1291d46_7, local_t2p_l614_a15f3c9119_8):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_bd33647d4b"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_bd33647d4b, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_bd33647d4b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1670_bd33647d4b = True
    with state._heap.frame(state, (local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1, local_t2p_l608_0813a5c274_2, local_t2p_l609_8eb6f84026_3, local_t2p_l610_8fcb7e5587_4, local_t2p_l611_023b6f0a0f_5, local_t2p_l612_762577214f_6, local_t2p_l613_d8b1291d46_7, local_t2p_l614_a15f3c9119_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("service")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l615_35d3ad9da5_12 = value_12
                _roots.scopes[-1].append(local_t2p_l615_35d3ad9da5_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("mixin")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l616_95e6760c10_16 = value_16
                _roots.scopes[-1].append(local_t2p_l616_95e6760c10_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("value")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l617_d121c3d9aa_20 = value_20
                _roots.scopes[-1].append(local_t2p_l617_d121c3d9aa_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l615_35d3ad9da5_12
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l607_d1388aeabe_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l612_762577214f_6.get()
                        value_31 = _Cell(value_30)
                        value_32 = local_t2p_l614_a15f3c9119_8.get()
                        value_33 = _Cell(value_32)
                        value_34 = _Vector([value_31, value_33], 2)
                        local_t2p_l618_d76d2823e2_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l618_d76d2823e2_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("getTarget")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_27, value_29, value_38, value_39, value_40)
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
            _stmt_stack.append([])
            try:
                value_44 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("isNullable")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("isNullable")
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_45, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l615_35d3ad9da5_12
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _roots.keep(_Vector([value_55], 1))
                        local_t2p_l619_1075a75d17_56 = _roots.bind(_Cell(value_56))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l619_1075a75d17_56)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("isNullable")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_49, value_51, value_60, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_64)
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l615_35d3ad9da5_12
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                        _stmt_stack[-1].append(value_68)
                        _roots.operands[0].append(value_68)
                        return value_68
                    except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l616_95e6760c10_16
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l613_d8b1291d46_7.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_72)
                if value_73:
                    value_75 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = _Cell("withProps")
                    _stmt_stack[-1].append(value_77)
                    value_78 = _Cell("withProps")
                    _stmt_stack[-1].append(value_78)
                    value_79 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_76, value_77, value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_83 = local_t2p_l613_d8b1291d46_7.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l615_35d3ad9da5_12
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _roots.keep(_Vector([value_84, value_88], 2))
                            local_t2p_l620_e3a4465859_89 = _roots.bind(_Cell(value_89))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_91 = _roots.keep(local_t2p_l620_e3a4465859_89)
                        value_92 = value_91
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = _Cell("withProps")
                    _stmt_stack[-1].append(value_94)
                    value_95 = _Cell(True)
                    _stmt_stack[-1].append(value_95)
                    value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_80, value_82, value_93, value_94, value_95)
                    _stmt_stack[-1].append(value_96)
                    value_74 = value_96
                else:
                    value_97 = local_t2p_l615_35d3ad9da5_12
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                    _stmt_stack[-1].append(value_99)
                    value_74 = value_99
                value_100 = _Cell(value_74)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l617_d121c3d9aa_20
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_104 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(True)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_104, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l621_978a7447ec_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l621_978a7447ec_106)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l621_978a7447ec_106
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = "get"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_110,))
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_109, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l622_45ac3b43a3_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l622_45ac3b43a3_113)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l621_978a7447ec_106
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = local_t2p_l622_45ac3b43a3_113
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_116, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l623_9ee99d117b_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l623_9ee99d117b_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_121 = local_t2p_l623_9ee99d117b_119
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l621_978a7447ec_106
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = local_t2p_l622_45ac3b43a3_113
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_127 = local_t2p_l615_35d3ad9da5_12
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l608_0813a5c274_2.get()
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l616_95e6760c10_16
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _roots.keep(_Vector([value_130, value_134, value_138], 3))
                            local_t2p_l624_a8286437f2_139 = _roots.bind(_Cell(value_139))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_141 = _roots.keep(local_t2p_l624_a8286437f2_139)
                        value_142 = value_141
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_122, value_124, value_126, value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = value_144
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_103, value_146)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_148 = local_t2p_l617_d121c3d9aa_20
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_232313f05355.fn_t2p_rt_core_ts_jsTypeof_131994____1f9ad5444f(state, value_151)
                value_153 = value_152
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_153,))
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = "function"
                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_156,))
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStrictEqual_116449____9c1f7bba35(state, value_155, value_158)
                value_160 = not (value_159)
                value_161 = value_160
                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_161,))
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_163)
                if value_164:
                    _stmt_stack.append([])
                    try:
                        value_165 = local_t2p_l617_d121c3d9aa_20
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166)
                        _stmt_stack[-1].append(value_167)
                        _roots.operands[0].append(value_167)
                        return value_167
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_168 = local_t2p_l617_d121c3d9aa_20
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                        _stmt_stack[-1].append(value_170)
                        local_t2p_l625_0c37b66775_170 = value_170
                        _roots.scopes[-1].append(local_t2p_l625_0c37b66775_170)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_172 = local_t2p_l625_0c37b66775_170
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = "bind"
                        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_174,))
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1255_251b4da8fa(state, value_173, value_176)
                        _stmt_stack[-1].append(value_177)
                        local_t2p_l626_61cc1c48af_177 = value_177
                        _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_177)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_179 = local_t2p_l625_0c37b66775_170
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = local_t2p_l626_61cc1c48af_177
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39112____96a7e7e75f(state, value_180, value_182)
                        _stmt_stack[-1].append(value_183)
                        local_t2p_l627_ec02110cf1_183 = value_183
                        _roots.scopes[-1].append(local_t2p_l627_ec02110cf1_183)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_185 = local_t2p_l627_ec02110cf1_183
                    value_186 = _Cell(value_185)
                    _stmt_stack[-1].append(value_186)
                    value_187 = local_t2p_l625_0c37b66775_170
                    value_188 = _Cell(value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = local_t2p_l626_61cc1c48af_177
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_191 = local_t2p_l616_95e6760c10_16
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192)
                                    _stmt_stack[-1].append(value_193)
                                    local_t2p_l628_7e537a3793_193 = value_193
                                    _roots.scopes[-1].append(local_t2p_l628_7e537a3793_193)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_195 = local_t2p_l628_7e537a3793_193
                                value_196 = value_195.tag
                                value_197 = value_196 == 0
                                value_198 = value_197
                                if not value_197:
                                    value_199 = local_t2p_l628_7e537a3793_193
                                    value_200 = value_199.tag
                                    value_201 = value_200 == 1
                                    value_198 = value_201
                                if value_198:
                                    value_203 = local_t2p_l615_35d3ad9da5_12
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_202 = value_205
                                else:
                                    value_206 = local_t2p_l628_7e537a3793_193
                                    value_202 = value_206
                                value_207 = _roots.keep(value_202)
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = _roots.keep(_Vector([value_208], 1))
                            local_t2p_l629_84820646ce_209 = _roots.bind(_Cell(value_209))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_211 = _roots.keep(local_t2p_l629_84820646ce_209)
                        value_212 = value_211
                    value_213 = _Cell(value_212)
                    _stmt_stack[-1].append(value_213)
                    value_214 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallPropertyMember_1295_1cec54a4ab(state, value_186, value_188, value_190, value_213)
                    _stmt_stack[-1].append(value_214)
                    value_215 = value_214
                _roots.operands[0].append(value_215)
                return value_215
            except (_Return, _Thrown) as _stmt_error:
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
                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_216)
                return value_216
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6ac65cd6de = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_6ac65cd6de(state, local_t2p_l702_aeca9e656a_0, local_t2p_l703_80f3c30de0_1, local_t2p_l704_98633b8250_2, local_t2p_l705_e7f5534963_3, local_t2p_l706_09657225a7_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_6ac65cd6de"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6ac65cd6de, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6ac65cd6de:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_6ac65cd6de = True
    with state._heap.frame(state, (local_t2p_l702_aeca9e656a_0, local_t2p_l703_80f3c30de0_1, local_t2p_l704_98633b8250_2, local_t2p_l705_e7f5534963_3, local_t2p_l706_09657225a7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l706_09657225a7_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l706_09657225a7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("@t2:async:16626:16638:arrayPattern")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_7, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l706_09657225a7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7447bbe46d = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_16_7447bbe46d(state, local_t2p_l749_43b5bcfde9_0, local_t2p_l750_a99328a5cb_1, local_t2p_l751_0ff01b33b6_2, local_t2p_l752_f592c34038_3, local_t2p_l753_373fe7cb50_4, local_t2p_l754_13cbea76dc_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_16_7447bbe46d"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7447bbe46d, unit_22cf4059b657, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7447bbe46d:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_d as unit_22cf4059b657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7447bbe46d = True
    with state._heap.frame(state, (local_t2p_l749_43b5bcfde9_0, local_t2p_l750_a99328a5cb_1, local_t2p_l751_0ff01b33b6_2, local_t2p_l752_f592c34038_3, local_t2p_l753_373fe7cb50_4, local_t2p_l754_13cbea76dc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l749_43b5bcfde9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l750_a99328a5cb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l754_13cbea76dc_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l751_0ff01b33b6_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l752_f592c34038_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l754_13cbea76dc_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l754_13cbea76dc_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArg_101704____8d13839372(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_fn_1650_55f5e15f48(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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
