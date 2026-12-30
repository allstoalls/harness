# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_63577f54a8(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f62655f6a73_s7432705f7377697463685f627265616b5f32383630"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_63577f54a8._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_63577f54a8(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9985be30a = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9985be30a(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5, local_t2p_l7_cf2c831fd4_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9985be30a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9985be30a, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9985be30a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9985be30a = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5, local_t2p_l7_cf2c831fd4_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("absCount")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l8_73d7c64049_10 = value_10
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("lastDigit")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l9_48b1474cb7_14 = value_14
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("lastTwoDigits")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l10_bfb1783f2d_18 = value_18
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l8_73d7c64049_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("Math")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l11_3de17e38ad_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l11_3de17e38ad_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "abs"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l12_ce5cecb714_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l11_3de17e38ad_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l12_ce5cecb714_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l13_7c5e0b83ce_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l13_7c5e0b83ce_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l11_3de17e38ad_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l12_ce5cecb714_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        try:
                            value_45 = local_t2p_l4_683efe3e44_3.get()
                            value_46 = _Cell(value_45)
                            value_47 = _Vector([value_46], 1)
                            local_t2p_l14_1e0578a88a_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l14_1e0578a88a_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l9_48b1474cb7_14
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l8_73d7c64049_10
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = 10.0
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185(state, value_61, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l10_bfb1783f2d_18
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l8_73d7c64049_10
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = 100.0
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185(state, value_73, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_80 = local_t2p_l10_bfb1783f2d_18
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = 11.0
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell("Ge")
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_83, value_86, value_87)
                        value_89 = value_88
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l15_c11a0aeb31_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = local_t2p_l15_c11a0aeb31_90
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                    if value_94:
                        value_96 = local_t2p_l10_bfb1783f2d_18
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = 19.0
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_100,))
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell("Le")
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_99, value_102, value_103)
                        value_105 = value_104
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                        _stmt_stack[-1].append(value_106)
                        value_95 = value_106
                    else:
                        value_107 = local_t2p_l15_c11a0aeb31_90
                        value_95 = value_107
                    value_108 = _roots.keep(value_95)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_109)
                if value_110:
                    try:
                        value_111 = local_t2p_l7_cf2c831fd4_6.get()
                        _roots.operands[0].append(value_111)
                        return value_111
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
                value_112 = local_t2p_l9_48b1474cb7_14
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = 1.0
                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_116,))
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_115, value_118)
                value_120 = value_119
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_120,))
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_122)
                if value_123:
                    try:
                        value_124 = local_t2p_l5_b0cb50bf84_4.get()
                        _roots.operands[0].append(value_124)
                        return value_124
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
                        value_125 = local_t2p_l9_48b1474cb7_14
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = 2.0
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_129,))
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell("Ge")
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_128, value_131, value_132)
                        value_134 = value_133
                        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_134,))
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l16_0ee134e0ea_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_135)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_137 = local_t2p_l16_0ee134e0ea_135
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_138)
                    if value_139:
                        value_141 = local_t2p_l9_48b1474cb7_14
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = 4.0
                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_145,))
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell("Le")
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_144, value_147, value_148)
                        value_150 = value_149
                        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_150,))
                        _stmt_stack[-1].append(value_151)
                        value_140 = value_151
                    else:
                        value_152 = local_t2p_l16_0ee134e0ea_135
                        value_140 = value_152
                    value_153 = _roots.keep(value_140)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_154)
                if value_155:
                    try:
                        value_156 = local_t2p_l6_67104717c4_5.get()
                        _roots.operands[0].append(value_156)
                        return value_156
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
            try:
                value_157 = local_t2p_l7_cf2c831fd4_6.get()
                _roots.operands[0].append(value_157)
                return value_157
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_158)
                return value_158
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_82e053da64 = False
def fn____npm_cache_packages_e149b34141797f1bdf_82e053da64(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_82e053da64"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_82e053da64, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_82e053da64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_82e053da64 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_113e5153c3.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("error")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("() => {\n    const Sizable = {\n        string: {\n            unit: {\n                one: \"сімвал\",\n                few: \"сімвалы\",\n                many: \"сімвалаў\",\n            },\n            verb: \"мець\",\n        },\n        array: {\n            unit: {\n                one: \"элемент\",\n                few: \"элементы\",\n                many: \"элементаў\",\n            },\n            verb: \"мець\",\n        },\n        set: {\n            unit: {\n                one: \"элемент\",\n                few: \"элементы\",\n                many: \"элементаў\",\n            },\n            verb: \"мець\",\n        },\n        map: {\n            unit: {\n                one: \"элемент\",\n                few: \"элементы\",\n                many: \"элементаў\",\n            },\n            verb: \"мець\",\n        },\n        file: {\n            unit: {\n                one: \"байт\",\n                few: \"байты\",\n                many: \"байтаў\",\n            },\n            verb: \"мець\",\n        },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"увод\",\n        email: \"email адрас\",\n        url: \"URL\",\n        emoji: \"эмодзі\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"ISO дата і час\",\n        date: \"ISO дата\",\n        time: \"ISO час\",\n        duration: \"ISO працягласць\",\n        ipv4: \"IPv4 адрас\",\n        ipv6: \"IPv6 адрас\",\n        mac: \"MAC адрас\",\n        cidrv4: \"IPv4 дыяпазон\",\n        cidrv6: \"IPv6 дыяпазон\",\n        base64: \"радок у фармаце base64\",\n        base64url: \"радок у фармаце base64url\",\n        json_string: \"JSON радок\",\n        e164: \"нумар E.164\",\n        credit_card: \"нумар крэдытнай карты\",\n        currency_code: \"код валюты\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"увод\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n        number: \"лік\",\n        array: \"масіў\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Няправільны ўвод: чакаўся instanceof ${issue.expected}, атрымана ${received}`;\n                }\n                return `Няправільны ўвод: чакаўся ${expected}, атрымана ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Няправільны ўвод: чакалася ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Няправільны варыянт: чакаўся адзін з ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    const maxValue = Number(issue.maximum);\n                    const unit = getBelarusianPlural(maxValue, sizing.unit.one, sizing.unit.few, sizing.unit.many);\n                    return `Занадта вялікі: чакалася, што ${issue.origin ?? \"значэнне\"} павінна ${sizing.verb} ${adj}${issue.maximum.toString()} ${unit}`;\n                }\n                return `Занадта вялікі: чакалася, што ${issue.origin ?? \"значэнне\"} павінна быць ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    const minValue = Number(issue.minimum);\n                    const unit = getBelarusianPlural(minValue, sizing.unit.one, sizing.unit.few, sizing.unit.many);\n                    return `Занадта малы: чакалася, што ${issue.origin} павінна ${sizing.verb} ${adj}${issue.minimum.toString()} ${unit}`;\n                }\n                return `Занадта малы: чакалася, што ${issue.origin} павінна быць ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Няправільны радок: павінен пачынацца з \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Няправільны радок: павінен заканчвацца на \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Няправільны радок: павінен змяшчаць \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Няправільны радок: павінен адпавядаць шаблону ${_issue.pattern}`;\n                return `Няправільны ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Няправільны лік: павінен быць кратным ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Нераспазнаны ${issue.keys.length > 1 ? \"ключы\" : \"ключ\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Няправільны ключ у ${issue.origin}`;\n            case \"invalid_union\":\n                return \"Няправільны ўвод\";\n            case \"invalid_element\":\n                return `Няправільнае значэнне ў ${issue.origin}`;\n            default:\n                return `Няправільны ўвод`;\n        }\n    };\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_c8e36f6ad9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c8e36f6ad9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c8e36f6ad9), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_3, value_4, value_5, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c19e7ad70 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c19e7ad70(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c19e7ad70"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c19e7ad70, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c19e7ad70:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c19e7ad70 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l17_abcbcd630c_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l17_abcbcd630c_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_742c636202 = False
def fn____npm_cache_packages_e149b34141797f1bdf_742c636202(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_742c636202"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_742c636202, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_742c636202:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_742c636202 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_812d98b4f0.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_812d98b4f0.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_812d98b4f0.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0320a502f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0320a502f7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0320a502f7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0320a502f7, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0320a502f7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0320a502f7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_812d98b4f0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_a90e8d0872(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a90e8d0872, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a90e8d0872), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l18_8601e4b9fd_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l18_8601e4b9fd_10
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

def fn____npm_cache_packages_e149b34141797f1bdf_1e109bdd07(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1e109bdd07"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l19_4c1a73dcb3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l19_4c1a73dcb3_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b21cb18a59 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b21cb18a59(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b21cb18a59"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b21cb18a59, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b21cb18a59:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b21cb18a59 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a9a2c2da = False
def fn____npm_cache_packages_e149b34141797f1bdf_f4a9a2c2da(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3, local_t2p_l24_80c640f929_4, local_t2p_l25_e68f9c066f_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f4a9a2c2da"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a9a2c2da, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a9a2c2da:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a9a2c2da = True
    with state._heap.frame(state, (local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3, local_t2p_l24_80c640f929_4, local_t2p_l25_e68f9c066f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l20_414de710bd_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l25_e68f9c066f_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_10, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l26_3953cfda15_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l26_3953cfda15_13
                    value_16 = value_15.tag
                    value_17 = value_16 == 0
                    value_18 = value_17
                    if not value_17:
                        value_19 = local_t2p_l26_3953cfda15_13
                        value_20 = value_19.tag
                        value_21 = value_20 == 1
                        value_18 = value_21
                    if value_18:
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_23)
                        value_22 = value_23
                    else:
                        value_24 = local_t2p_l26_3953cfda15_13
                        value_22 = value_24
                    value_25 = _roots.keep(value_22)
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
            try:
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_53f6abe1b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_53f6abe1b2(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_53f6abe1b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_53f6abe1b2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_53f6abe1b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_53f6abe1b2 = True
    with state._heap.frame(state, (local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l27_bbe1d21ecf_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l31_c45a39a612_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l28_fa5f01525c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l29_4c5d1997b2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l30_f4b3324412_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l31_c45a39a612_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_f4a9a2c2da(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4573bba669 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4573bba669(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4573bba669"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4573bba669, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4573bba669:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4573bba669 = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l33_2273933e52_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l35_b2aa569bbd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l32_adacdc6612_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l35_b2aa569bbd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35_b2aa569bbd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l35_b2aa569bbd_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l35_b2aa569bbd_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn____npm_cache_packages_e149b34141797f1bdf_f9985be30a(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4441b088b4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4441b088b4(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l41_2e65edf862_5, local_t2p_l42_cf6373f4d7_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4441b088b4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4441b088b4, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4441b088b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4441b088b4 = True
    with state._heap.frame(state, (local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l41_2e65edf862_5, local_t2p_l42_cf6373f4d7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l42_cf6373f4d7_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("code")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l43_afdf41e8b9_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l44_98e87f3811_12 = 11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_14 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l44_98e87f3811_12
                                    value_17 = value_16 == 11
                                    value_18 = value_17
                                    if value_17:
                                        value_19 = local_t2p_l43_afdf41e8b9_11
                                        value_20 = "invalid_type"
                                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._equal_e18b50ad06c684(value_19, value_21)
                                        value_18 = value_22
                                    if value_18:
                                        def value_23():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_23()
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
                                    value_24 = local_t2p_l44_98e87f3811_12
                                    value_25 = value_24 == 11
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l43_afdf41e8b9_11
                                        value_28 = "invalid_value"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._equal_e18b50ad06c684(value_27, value_29)
                                        value_26 = value_30
                                    if value_26:
                                        def value_31():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_31()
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
                                    value_32 = local_t2p_l44_98e87f3811_12
                                    value_33 = value_32 == 11
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l43_afdf41e8b9_11
                                        value_36 = "too_big"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._equal_e18b50ad06c684(value_35, value_37)
                                        value_34 = value_38
                                    if value_34:
                                        def value_39():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_39()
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
                                    value_40 = local_t2p_l44_98e87f3811_12
                                    value_41 = value_40 == 11
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l43_afdf41e8b9_11
                                        value_44 = "too_small"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _storage._equal_e18b50ad06c684(value_43, value_45)
                                        value_42 = value_46
                                    if value_42:
                                        def value_47():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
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
                                    value_48 = local_t2p_l44_98e87f3811_12
                                    value_49 = value_48 == 11
                                    value_50 = value_49
                                    if value_49:
                                        value_51 = local_t2p_l43_afdf41e8b9_11
                                        value_52 = "invalid_format"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._equal_e18b50ad06c684(value_51, value_53)
                                        value_50 = value_54
                                    if value_50:
                                        def value_55():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_55()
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
                                    value_56 = local_t2p_l44_98e87f3811_12
                                    value_57 = value_56 == 11
                                    value_58 = value_57
                                    if value_57:
                                        value_59 = local_t2p_l43_afdf41e8b9_11
                                        value_60 = "not_multiple_of"
                                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._equal_e18b50ad06c684(value_59, value_61)
                                        value_58 = value_62
                                    if value_58:
                                        def value_63():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_63()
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
                                    value_64 = local_t2p_l44_98e87f3811_12
                                    value_65 = value_64 == 11
                                    value_66 = value_65
                                    if value_65:
                                        value_67 = local_t2p_l43_afdf41e8b9_11
                                        value_68 = "unrecognized_keys"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _storage._equal_e18b50ad06c684(value_67, value_69)
                                        value_66 = value_70
                                    if value_66:
                                        def value_71():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_71()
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
                                    value_72 = local_t2p_l44_98e87f3811_12
                                    value_73 = value_72 == 11
                                    value_74 = value_73
                                    if value_73:
                                        value_75 = local_t2p_l43_afdf41e8b9_11
                                        value_76 = "invalid_key"
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _storage._equal_e18b50ad06c684(value_75, value_77)
                                        value_74 = value_78
                                    if value_74:
                                        def value_79():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_79()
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
                                    value_80 = local_t2p_l44_98e87f3811_12
                                    value_81 = value_80 == 11
                                    value_82 = value_81
                                    if value_81:
                                        value_83 = local_t2p_l43_afdf41e8b9_11
                                        value_84 = "invalid_union"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _storage._equal_e18b50ad06c684(value_83, value_85)
                                        value_82 = value_86
                                    if value_82:
                                        def value_87():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_87()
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
                                    value_88 = local_t2p_l44_98e87f3811_12
                                    value_89 = value_88 == 11
                                    value_90 = value_89
                                    if value_89:
                                        value_91 = local_t2p_l43_afdf41e8b9_11
                                        value_92 = "invalid_element"
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._equal_e18b50ad06c684(value_91, value_93)
                                        value_90 = value_94
                                    if value_90:
                                        def value_95():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 9
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_95()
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
                                    value_96 = local_t2p_l44_98e87f3811_12
                                    value_97 = value_96 == 11
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            try:
                                                local_t2p_l44_98e87f3811_12 = 10
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_98()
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
                                    value_99 = local_t2p_l44_98e87f3811_12
                                    value_100 = value_99 <= 0
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_102 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(False)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_102, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l45_43479e4ff3_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_104)
                                                    with _roots.heap.statement_context:
                                                        value_106 = _Cell("receivedType")
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(False)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_106, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l46_1d7e83e9bb_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("received")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l47_e24738c294_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l45_43479e4ff3_104
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_116 = local_t2p_l38_1ba6fabe56_2.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = _Cell(value_116)
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = local_t2p_l42_cf6373f4d7_6.get()
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = _Cell(value_120)
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell(value_123)
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_119, value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                local_t2p_l48_6e13c3f6c3_125 = value_125
                                                                _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_125)
                                                            value_127 = local_t2p_l48_6e13c3f6c3_125
                                                            value_128 = value_127.tag
                                                            value_129 = value_128 == 0
                                                            value_130 = value_129
                                                            if not value_129:
                                                                value_131 = local_t2p_l48_6e13c3f6c3_125
                                                                value_132 = value_131.tag
                                                                value_133 = value_132 == 1
                                                                value_130 = value_133
                                                            if value_130:
                                                                value_135 = local_t2p_l42_cf6373f4d7_6.get()
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _Cell(value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_136, value_137)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_134 = value_138
                                                            else:
                                                                value_139 = local_t2p_l48_6e13c3f6c3_125
                                                                value_134 = value_139
                                                            value_140 = _roots.keep(value_134)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_141)
                                                    with _roots.heap.statement_context:
                                                        value_143 = local_t2p_l46_1d7e83e9bb_108
                                                        value_144 = _Cell(value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_145 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                local_t2p_l49_dfa465f779_147 = value_147
                                                                _roots.scopes[-1].append(local_t2p_l49_dfa465f779_147)
                                                            with _roots.heap.statement_context:
                                                                value_149 = local_t2p_l49_dfa465f779_147
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = "parsedType"
                                                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell(value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_150, value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                local_t2p_l50_a93244f920_154 = value_154
                                                                _roots.scopes[-1].append(local_t2p_l50_a93244f920_154)
                                                            with _roots.heap.statement_context:
                                                                value_156 = local_t2p_l49_dfa465f779_147
                                                                value_157 = _Cell(value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = local_t2p_l50_a93244f920_154
                                                                value_159 = _Cell(value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_157, value_159)
                                                                _stmt_stack[-1].append(value_160)
                                                                local_t2p_l51_495981ac44_160 = value_160
                                                                _roots.scopes[-1].append(local_t2p_l51_495981ac44_160)
                                                            value_162 = local_t2p_l51_495981ac44_160
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = local_t2p_l49_dfa465f779_147
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = local_t2p_l50_a93244f920_154
                                                            value_167 = _Cell(value_166)
                                                            _stmt_stack[-1].append(value_167)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_168 = local_t2p_l42_cf6373f4d7_6.get()
                                                                    _stmt_stack[-1].append(value_168)
                                                                    value_169 = _Cell(value_168)
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = _Cell("input")
                                                                    _stmt_stack[-1].append(value_170)
                                                                    value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                                                    _stmt_stack[-1].append(value_171)
                                                                    value_172 = _Cell(value_171)
                                                                    _stmt_stack[-1].append(value_172)
                                                                    value_173 = _roots.keep(_Vector([value_172], 1))
                                                                    local_t2p_l52_4223434bf1_173 = _roots.bind(_Cell(value_173))
                                                                value_175 = _roots.keep(local_t2p_l52_4223434bf1_173)
                                                                value_176 = value_175
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_163, value_165, value_167, value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            value_179 = value_178
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_180)
                                                    with _roots.heap.statement_context:
                                                        value_182 = local_t2p_l47_e24738c294_112
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_184 = local_t2p_l38_1ba6fabe56_2.get()
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = local_t2p_l46_1d7e83e9bb_108
                                                                value_189 = _Cell(value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell(value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_187, value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                local_t2p_l53_5fc9cb59f5_192 = value_192
                                                                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_192)
                                                            value_194 = local_t2p_l53_5fc9cb59f5_192
                                                            value_195 = value_194.tag
                                                            value_196 = value_195 == 0
                                                            value_197 = value_196
                                                            if not value_196:
                                                                value_198 = local_t2p_l53_5fc9cb59f5_192
                                                                value_199 = value_198.tag
                                                                value_200 = value_199 == 1
                                                                value_197 = value_200
                                                            if value_197:
                                                                value_202 = local_t2p_l46_1d7e83e9bb_108
                                                                value_203 = _Cell(value_202)
                                                                _stmt_stack[-1].append(value_203)
                                                                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_201 = value_204
                                                            else:
                                                                value_205 = local_t2p_l53_5fc9cb59f5_192
                                                                value_201 = value_205
                                                            value_206 = _roots.keep(value_201)
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_207)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_209 = _Cell("/^[A-Z]/")
                                                                _stmt_stack[-1].append(value_209)
                                                                value_210 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_209)
                                                                _stmt_stack[-1].append(value_210)
                                                                local_t2p_l54_0591951947_210 = value_210
                                                                _roots.scopes[-1].append(local_t2p_l54_0591951947_210)
                                                            with _roots.heap.statement_context:
                                                                value_212 = local_t2p_l54_0591951947_210
                                                                value_213 = _Cell(value_212)
                                                                _stmt_stack[-1].append(value_213)
                                                                value_214 = "test"
                                                                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                                                _stmt_stack[-1].append(value_215)
                                                                value_216 = _Cell(value_215)
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_213, value_216)
                                                                _stmt_stack[-1].append(value_217)
                                                                local_t2p_l55_88de113ff7_217 = value_217
                                                                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_217)
                                                            with _roots.heap.statement_context:
                                                                value_219 = local_t2p_l54_0591951947_210
                                                                value_220 = _Cell(value_219)
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = local_t2p_l55_88de113ff7_217
                                                                value_222 = _Cell(value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_220, value_222)
                                                                _stmt_stack[-1].append(value_223)
                                                                local_t2p_l56_3eec12e389_223 = value_223
                                                                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_223)
                                                            value_225 = local_t2p_l56_3eec12e389_223
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = local_t2p_l54_0591951947_210
                                                            value_228 = _Cell(value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = local_t2p_l55_88de113ff7_217
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_231 = local_t2p_l42_cf6373f4d7_6.get()
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = _Cell(value_231)
                                                                    _stmt_stack[-1].append(value_232)
                                                                    value_233 = _Cell("expected")
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                                                                    _stmt_stack[-1].append(value_234)
                                                                    value_235 = _Cell(value_234)
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = _roots.keep(_Vector([value_235], 1))
                                                                    local_t2p_l57_b6d032597d_236 = _roots.bind(_Cell(value_236))
                                                                value_238 = _roots.keep(local_t2p_l57_b6d032597d_236)
                                                                value_239 = value_238
                                                            value_240 = _Cell(value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_226, value_228, value_230, value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = value_241
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_243)
                                                        if value_244:
                                                            with _roots.heap.statement_context:
                                                                value_245 = "Няправільны ўвод: чакаўся instanceof "
                                                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = _Cell(value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = local_t2p_l42_cf6373f4d7_6.get()
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = _Cell(value_248)
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_249, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = _Cell(value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_247, value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = _Cell(value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = ", атрымана "
                                                                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = local_t2p_l47_e24738c294_112
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = _Cell(value_262)
                                                                _stmt_stack[-1].append(value_263)
                                                                value_264 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_263)
                                                                _stmt_stack[-1].append(value_264)
                                                                value_265 = _Cell(value_264)
                                                                _stmt_stack[-1].append(value_265)
                                                                value_266 = ""
                                                                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = _Cell(value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_265, value_268)
                                                                _stmt_stack[-1].append(value_269)
                                                                value_270 = _Cell(value_269)
                                                                _stmt_stack[-1].append(value_270)
                                                                value_271 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_259, value_270)
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = _Cell(value_271)
                                                                _stmt_stack[-1].append(value_272)
                                                                value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_256, value_272)
                                                                _stmt_stack[-1].append(value_273)
                                                                raise _Return(value_273)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_274 = "Няправільны ўвод: чакаўся "
                                                        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = _Cell(value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = local_t2p_l45_43479e4ff3_104
                                                        value_278 = _Cell(value_277)
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell(value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_276, value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = ", атрымана "
                                                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = _Cell(value_286)
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = local_t2p_l47_e24738c294_112
                                                        value_289 = _Cell(value_288)
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = _Cell(value_290)
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = _Cell(value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = ""
                                                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_293, value_296)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_287, value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_284, value_300)
                                                        _stmt_stack[-1].append(value_301)
                                                        raise _Return(value_301)
                                        value_101()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_302 = local_t2p_l44_98e87f3811_12
                                    value_303 = value_302 <= 1
                                    if value_303:
                                        def value_304():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            with _roots.heap.statement_context:
                                                value_305 = local_t2p_l42_cf6373f4d7_6.get()
                                                _stmt_stack[-1].append(value_305)
                                                value_306 = _Cell(value_305)
                                                _stmt_stack[-1].append(value_306)
                                                value_307 = _Cell("values")
                                                _stmt_stack[-1].append(value_307)
                                                value_308 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_306, value_307)
                                                _stmt_stack[-1].append(value_308)
                                                value_309 = _Cell(value_308)
                                                _stmt_stack[-1].append(value_309)
                                                value_310 = _Cell("length")
                                                _stmt_stack[-1].append(value_310)
                                                value_311 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_309, value_310)
                                                _stmt_stack[-1].append(value_311)
                                                value_312 = _Cell(value_311)
                                                _stmt_stack[-1].append(value_312)
                                                value_313 = 1.0
                                                value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_313,))
                                                _stmt_stack[-1].append(value_314)
                                                value_315 = _Cell(value_314)
                                                _stmt_stack[-1].append(value_315)
                                                value_316 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_312, value_315)
                                                value_317 = value_316
                                                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_317,))
                                                _stmt_stack[-1].append(value_318)
                                                value_319 = _Cell(value_318)
                                                _stmt_stack[-1].append(value_319)
                                                value_320 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_319)
                                                if value_320:
                                                    with _roots.heap.statement_context:
                                                        value_321 = "Няправільны ўвод: чакалася "
                                                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_324 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_324)
                                                                value_325 = _Cell(value_324)
                                                                _stmt_stack[-1].append(value_325)
                                                                value_326 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_325)
                                                                _stmt_stack[-1].append(value_326)
                                                                local_t2p_l58_6c79e4146d_326 = value_326
                                                                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_326)
                                                            with _roots.heap.statement_context:
                                                                value_328 = local_t2p_l58_6c79e4146d_326
                                                                value_329 = _Cell(value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = "stringifyPrimitive"
                                                                value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_329, value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                local_t2p_l59_1390630493_333 = value_333
                                                                _roots.scopes[-1].append(local_t2p_l59_1390630493_333)
                                                            with _roots.heap.statement_context:
                                                                value_335 = local_t2p_l58_6c79e4146d_326
                                                                value_336 = _Cell(value_335)
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = local_t2p_l59_1390630493_333
                                                                value_338 = _Cell(value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_336, value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                local_t2p_l60_9f8a8b22eb_339 = value_339
                                                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_339)
                                                            value_341 = local_t2p_l60_9f8a8b22eb_339
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = local_t2p_l58_6c79e4146d_326
                                                            value_344 = _Cell(value_343)
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = local_t2p_l59_1390630493_333
                                                            value_346 = _Cell(value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_347 = local_t2p_l42_cf6373f4d7_6.get()
                                                                    _stmt_stack[-1].append(value_347)
                                                                    value_348 = _Cell(value_347)
                                                                    _stmt_stack[-1].append(value_348)
                                                                    value_349 = _Cell("values")
                                                                    _stmt_stack[-1].append(value_349)
                                                                    value_350 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_348, value_349)
                                                                    _stmt_stack[-1].append(value_350)
                                                                    value_351 = _Cell(value_350)
                                                                    _stmt_stack[-1].append(value_351)
                                                                    value_352 = 0.0
                                                                    value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_352,))
                                                                    _stmt_stack[-1].append(value_353)
                                                                    value_354 = _Cell(value_353)
                                                                    _stmt_stack[-1].append(value_354)
                                                                    value_355 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_351, value_354)
                                                                    _stmt_stack[-1].append(value_355)
                                                                    value_356 = _Cell(value_355)
                                                                    _stmt_stack[-1].append(value_356)
                                                                    value_357 = _roots.keep(_Vector([value_356], 1))
                                                                    local_t2p_l61_2f58a2b6a6_357 = _roots.bind(_Cell(value_357))
                                                                value_359 = _roots.keep(local_t2p_l61_2f58a2b6a6_357)
                                                                value_360 = value_359
                                                            value_361 = _Cell(value_360)
                                                            _stmt_stack[-1].append(value_361)
                                                            value_362 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_342, value_344, value_346, value_361)
                                                            _stmt_stack[-1].append(value_362)
                                                            value_363 = value_362
                                                        value_364 = _Cell(value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_364)
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = _Cell(value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = ""
                                                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_366, value_369)
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = _Cell(value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_323, value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                        raise _Return(value_372)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_373 = "Няправільны варыянт: чакаўся адзін з "
                                                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                                                _stmt_stack[-1].append(value_374)
                                                value_375 = _Cell(value_374)
                                                _stmt_stack[-1].append(value_375)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_376 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = _Cell(value_376)
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_377)
                                                        _stmt_stack[-1].append(value_378)
                                                        local_t2p_l62_b3013a9588_378 = value_378
                                                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_378)
                                                    with _roots.heap.statement_context:
                                                        value_380 = local_t2p_l62_b3013a9588_378
                                                        value_381 = _Cell(value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = "joinValues"
                                                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_381, value_384)
                                                        _stmt_stack[-1].append(value_385)
                                                        local_t2p_l63_db453540ac_385 = value_385
                                                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_385)
                                                    with _roots.heap.statement_context:
                                                        value_387 = local_t2p_l62_b3013a9588_378
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = local_t2p_l63_db453540ac_385
                                                        value_390 = _Cell(value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_388, value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        local_t2p_l64_adcd6ff785_391 = value_391
                                                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_391)
                                                    value_393 = local_t2p_l64_adcd6ff785_391
                                                    value_394 = _Cell(value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = local_t2p_l62_b3013a9588_378
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = local_t2p_l63_db453540ac_385
                                                    value_398 = _Cell(value_397)
                                                    _stmt_stack[-1].append(value_398)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_399 = local_t2p_l42_cf6373f4d7_6.get()
                                                            _stmt_stack[-1].append(value_399)
                                                            value_400 = _Cell(value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = _Cell("values")
                                                            _stmt_stack[-1].append(value_401)
                                                            value_402 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_400, value_401)
                                                            _stmt_stack[-1].append(value_402)
                                                            value_403 = _Cell(value_402)
                                                            _stmt_stack[-1].append(value_403)
                                                            value_404 = "|"
                                                            value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = _Cell(value_405)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = _roots.keep(_Vector([value_403, value_406], 2))
                                                            local_t2p_l65_f9c133897b_407 = _roots.bind(_Cell(value_407))
                                                        value_409 = _roots.keep(local_t2p_l65_f9c133897b_407)
                                                        value_410 = value_409
                                                    value_411 = _Cell(value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    value_412 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_394, value_396, value_398, value_411)
                                                    _stmt_stack[-1].append(value_412)
                                                    value_413 = value_412
                                                value_414 = _Cell(value_413)
                                                _stmt_stack[-1].append(value_414)
                                                value_415 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_414)
                                                _stmt_stack[-1].append(value_415)
                                                value_416 = _Cell(value_415)
                                                _stmt_stack[-1].append(value_416)
                                                value_417 = ""
                                                value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                                                _stmt_stack[-1].append(value_418)
                                                value_419 = _Cell(value_418)
                                                _stmt_stack[-1].append(value_419)
                                                value_420 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_416, value_419)
                                                _stmt_stack[-1].append(value_420)
                                                value_421 = _Cell(value_420)
                                                _stmt_stack[-1].append(value_421)
                                                value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_375, value_421)
                                                _stmt_stack[-1].append(value_422)
                                                raise _Return(value_422)
                                        value_304()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_423 = local_t2p_l44_98e87f3811_12
                                    value_424 = value_423 <= 2
                                    if value_424:
                                        def value_425():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_426 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_426)
                                                        value_427 = _Cell(False)
                                                        _stmt_stack[-1].append(value_427)
                                                        value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_426, value_427)
                                                        _stmt_stack[-1].append(value_428)
                                                        local_t2p_l66_5e235f308e_428 = value_428
                                                        _roots.scopes[-1].append(local_t2p_l66_5e235f308e_428)
                                                    with _roots.heap.statement_context:
                                                        value_430 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = _Cell(False)
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_430, value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        local_t2p_l67_c324e1f797_432 = value_432
                                                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_432)
                                                    with _roots.heap.statement_context:
                                                        value_434 = local_t2p_l66_5e235f308e_428
                                                        value_435 = _Cell(value_434)
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = local_t2p_l42_cf6373f4d7_6.get()
                                                        _stmt_stack[-1].append(value_436)
                                                        value_437 = _Cell(value_436)
                                                        _stmt_stack[-1].append(value_437)
                                                        value_438 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_438)
                                                        value_439 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_437, value_438)
                                                        _stmt_stack[-1].append(value_439)
                                                        value_440 = _Cell(value_439)
                                                        _stmt_stack[-1].append(value_440)
                                                        value_441 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_440)
                                                        if value_441:
                                                            value_443 = "<="
                                                            value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
                                                            _stmt_stack[-1].append(value_444)
                                                            value_442 = value_444
                                                        else:
                                                            value_445 = "<"
                                                            value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_445,))
                                                            _stmt_stack[-1].append(value_446)
                                                            value_442 = value_446
                                                        value_447 = _Cell(value_442)
                                                        _stmt_stack[-1].append(value_447)
                                                        value_448 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_435, value_447)
                                                    with _roots.heap.statement_context:
                                                        value_449 = local_t2p_l67_c324e1f797_432
                                                        value_450 = _Cell(value_449)
                                                        _stmt_stack[-1].append(value_450)
                                                        value_451 = local_t2p_l36_817f2a98e4_0.get()
                                                        _stmt_stack[-1].append(value_451)
                                                        value_452 = _Cell(value_451)
                                                        _stmt_stack[-1].append(value_452)
                                                        value_453 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_452)
                                                        _stmt_stack[-1].append(value_453)
                                                        value_454 = _Cell(value_453)
                                                        _stmt_stack[-1].append(value_454)
                                                        value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_455)
                                                        value_456 = _Cell(value_455)
                                                        _stmt_stack[-1].append(value_456)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_457 = local_t2p_l42_cf6373f4d7_6.get()
                                                                _stmt_stack[-1].append(value_457)
                                                                value_458 = _Cell(value_457)
                                                                _stmt_stack[-1].append(value_458)
                                                                value_459 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_459)
                                                                value_460 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_458, value_459)
                                                                _stmt_stack[-1].append(value_460)
                                                                value_461 = _Cell(value_460)
                                                                _stmt_stack[-1].append(value_461)
                                                                value_462 = _roots.keep(_Vector([value_461], 1))
                                                                local_t2p_l68_7c1e8a52bd_462 = _roots.bind(_Cell(value_462))
                                                            value_464 = _roots.keep(local_t2p_l68_7c1e8a52bd_462)
                                                            value_465 = value_464
                                                        value_466 = _Cell(value_465)
                                                        _stmt_stack[-1].append(value_466)
                                                        value_467 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_467)
                                                        value_468 = _Cell(True)
                                                        _stmt_stack[-1].append(value_468)
                                                        value_469 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_454, value_456, value_466, value_467, value_468)
                                                        _stmt_stack[-1].append(value_469)
                                                        value_470 = _Cell(value_469)
                                                        _stmt_stack[-1].append(value_470)
                                                        value_471 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_450, value_470)
                                                    with _roots.heap.statement_context:
                                                        value_472 = local_t2p_l67_c324e1f797_432
                                                        value_473 = _Cell(value_472)
                                                        _stmt_stack[-1].append(value_473)
                                                        value_474 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_473)
                                                        _stmt_stack[-1].append(value_474)
                                                        value_475 = _Cell(value_474)
                                                        _stmt_stack[-1].append(value_475)
                                                        value_476 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_475)
                                                        if value_476:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_477 = _Cell("maxValue")
                                                                    _stmt_stack[-1].append(value_477)
                                                                    value_478 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_478)
                                                                    value_479 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_477, value_478)
                                                                    _stmt_stack[-1].append(value_479)
                                                                    local_t2p_l69_b7c6e616fa_479 = value_479
                                                                    _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_479)
                                                                with _roots.heap.statement_context:
                                                                    value_481 = _Cell("unit")
                                                                    _stmt_stack[-1].append(value_481)
                                                                    value_482 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_482)
                                                                    value_483 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_481, value_482)
                                                                    _stmt_stack[-1].append(value_483)
                                                                    local_t2p_l70_df915044d4_483 = value_483
                                                                    _roots.scopes[-1].append(local_t2p_l70_df915044d4_483)
                                                                with _roots.heap.statement_context:
                                                                    value_485 = local_t2p_l69_b7c6e616fa_479
                                                                    value_486 = _Cell(value_485)
                                                                    _stmt_stack[-1].append(value_486)
                                                                    value_487 = _Cell("Number")
                                                                    _stmt_stack[-1].append(value_487)
                                                                    value_488 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_488)
                                                                    value_489 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_487, value_488)
                                                                    _stmt_stack[-1].append(value_489)
                                                                    value_490 = _Cell(value_489)
                                                                    _stmt_stack[-1].append(value_490)
                                                                    value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_491)
                                                                    value_492 = _Cell(value_491)
                                                                    _stmt_stack[-1].append(value_492)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_493 = local_t2p_l42_cf6373f4d7_6.get()
                                                                            _stmt_stack[-1].append(value_493)
                                                                            value_494 = _Cell(value_493)
                                                                            _stmt_stack[-1].append(value_494)
                                                                            value_495 = _Cell("maximum")
                                                                            _stmt_stack[-1].append(value_495)
                                                                            value_496 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_494, value_495)
                                                                            _stmt_stack[-1].append(value_496)
                                                                            value_497 = _Cell(value_496)
                                                                            _stmt_stack[-1].append(value_497)
                                                                            value_498 = _roots.keep(_Vector([value_497], 1))
                                                                            local_t2p_l71_410ee583b3_498 = _roots.bind(_Cell(value_498))
                                                                        value_500 = _roots.keep(local_t2p_l71_410ee583b3_498)
                                                                        value_501 = value_500
                                                                    value_502 = _Cell(value_501)
                                                                    _stmt_stack[-1].append(value_502)
                                                                    value_503 = _Cell("Number")
                                                                    _stmt_stack[-1].append(value_503)
                                                                    value_504 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_504)
                                                                    value_505 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_490, value_492, value_502, value_503, value_504)
                                                                    _stmt_stack[-1].append(value_505)
                                                                    value_506 = _Cell(value_505)
                                                                    _stmt_stack[-1].append(value_506)
                                                                    value_507 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_486, value_506)
                                                                with _roots.heap.statement_context:
                                                                    value_508 = local_t2p_l70_df915044d4_483
                                                                    value_509 = _Cell(value_508)
                                                                    _stmt_stack[-1].append(value_509)
                                                                    value_510 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_be_js:50")
                                                                    _stmt_stack[-1].append(value_510)
                                                                    value_511 = _Cell("getBelarusianPlural")
                                                                    _stmt_stack[-1].append(value_511)
                                                                    value_512 = _Cell(4.0)
                                                                    _stmt_stack[-1].append(value_512)
                                                                    value_513 = _Cell("function getBelarusianPlural(count, one, few, many) {\n    const absCount = Math.abs(count);\n    const lastDigit = absCount % 10;\n    const lastTwoDigits = absCount % 100;\n    if (lastTwoDigits >= 11 && lastTwoDigits <= 19) {\n        return many;\n    }\n    if (lastDigit === 1) {\n        return one;\n    }\n    if (lastDigit >= 2 && lastDigit <= 4) {\n        return few;\n    }\n    return many;\n}")
                                                                    _stmt_stack[-1].append(value_513)
                                                                    value_514 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_514)
                                                                    value_515 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_515)
                                                                    def value_516():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return fn____npm_cache_packages_e149b34141797f1bdf_4573bba669(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_516()
                                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4573bba669, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4573bba669), (state, ))
                                                                    value_517 = _roots.keep(value_516())
                                                                    value_518 = _Cell(value_517)
                                                                    _stmt_stack[-1].append(value_518)
                                                                    value_519 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_510, value_511, value_512, value_513, value_514, value_515, value_518)
                                                                    _stmt_stack[-1].append(value_519)
                                                                    value_520 = _Cell(value_519)
                                                                    _stmt_stack[-1].append(value_520)
                                                                    value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_521)
                                                                    value_522 = _Cell(value_521)
                                                                    _stmt_stack[-1].append(value_522)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_523 = local_t2p_l69_b7c6e616fa_479
                                                                            value_524 = _Cell(value_523)
                                                                            _stmt_stack[-1].append(value_524)
                                                                            value_525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_524)
                                                                            _stmt_stack[-1].append(value_525)
                                                                            value_526 = _Cell(value_525)
                                                                            _stmt_stack[-1].append(value_526)
                                                                            value_527 = local_t2p_l67_c324e1f797_432
                                                                            value_528 = _Cell(value_527)
                                                                            _stmt_stack[-1].append(value_528)
                                                                            value_529 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_528)
                                                                            _stmt_stack[-1].append(value_529)
                                                                            value_530 = _Cell(value_529)
                                                                            _stmt_stack[-1].append(value_530)
                                                                            value_531 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_531)
                                                                            value_532 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_530, value_531)
                                                                            _stmt_stack[-1].append(value_532)
                                                                            value_533 = _Cell(value_532)
                                                                            _stmt_stack[-1].append(value_533)
                                                                            value_534 = _Cell("one")
                                                                            _stmt_stack[-1].append(value_534)
                                                                            value_535 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_533, value_534)
                                                                            _stmt_stack[-1].append(value_535)
                                                                            value_536 = _Cell(value_535)
                                                                            _stmt_stack[-1].append(value_536)
                                                                            value_537 = local_t2p_l67_c324e1f797_432
                                                                            value_538 = _Cell(value_537)
                                                                            _stmt_stack[-1].append(value_538)
                                                                            value_539 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_538)
                                                                            _stmt_stack[-1].append(value_539)
                                                                            value_540 = _Cell(value_539)
                                                                            _stmt_stack[-1].append(value_540)
                                                                            value_541 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_541)
                                                                            value_542 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_540, value_541)
                                                                            _stmt_stack[-1].append(value_542)
                                                                            value_543 = _Cell(value_542)
                                                                            _stmt_stack[-1].append(value_543)
                                                                            value_544 = _Cell("few")
                                                                            _stmt_stack[-1].append(value_544)
                                                                            value_545 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_543, value_544)
                                                                            _stmt_stack[-1].append(value_545)
                                                                            value_546 = _Cell(value_545)
                                                                            _stmt_stack[-1].append(value_546)
                                                                            value_547 = local_t2p_l67_c324e1f797_432
                                                                            value_548 = _Cell(value_547)
                                                                            _stmt_stack[-1].append(value_548)
                                                                            value_549 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_548)
                                                                            _stmt_stack[-1].append(value_549)
                                                                            value_550 = _Cell(value_549)
                                                                            _stmt_stack[-1].append(value_550)
                                                                            value_551 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_551)
                                                                            value_552 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_550, value_551)
                                                                            _stmt_stack[-1].append(value_552)
                                                                            value_553 = _Cell(value_552)
                                                                            _stmt_stack[-1].append(value_553)
                                                                            value_554 = _Cell("many")
                                                                            _stmt_stack[-1].append(value_554)
                                                                            value_555 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_553, value_554)
                                                                            _stmt_stack[-1].append(value_555)
                                                                            value_556 = _Cell(value_555)
                                                                            _stmt_stack[-1].append(value_556)
                                                                            value_557 = _roots.keep(_Vector([value_526, value_536, value_546, value_556], 4))
                                                                            local_t2p_l72_8a8b358134_557 = _roots.bind(_Cell(value_557))
                                                                        value_559 = _roots.keep(local_t2p_l72_8a8b358134_557)
                                                                        value_560 = value_559
                                                                    value_561 = _Cell(value_560)
                                                                    _stmt_stack[-1].append(value_561)
                                                                    value_562 = _Cell("getBelarusianPlural")
                                                                    _stmt_stack[-1].append(value_562)
                                                                    value_563 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_563)
                                                                    value_564 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_520, value_522, value_561, value_562, value_563)
                                                                    _stmt_stack[-1].append(value_564)
                                                                    value_565 = _Cell(value_564)
                                                                    _stmt_stack[-1].append(value_565)
                                                                    value_566 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_509, value_565)
                                                                with _roots.heap.statement_context:
                                                                    value_567 = "Занадта вялікі: чакалася, што "
                                                                    value_568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_567,))
                                                                    _stmt_stack[-1].append(value_568)
                                                                    value_569 = _Cell(value_568)
                                                                    _stmt_stack[-1].append(value_569)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_570 = local_t2p_l42_cf6373f4d7_6.get()
                                                                            _stmt_stack[-1].append(value_570)
                                                                            value_571 = _Cell(value_570)
                                                                            _stmt_stack[-1].append(value_571)
                                                                            value_572 = _Cell("origin")
                                                                            _stmt_stack[-1].append(value_572)
                                                                            value_573 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_571, value_572)
                                                                            _stmt_stack[-1].append(value_573)
                                                                            local_t2p_l73_0c46b7f83c_573 = value_573
                                                                            _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_573)
                                                                        value_575 = local_t2p_l73_0c46b7f83c_573
                                                                        value_576 = value_575.tag
                                                                        value_577 = value_576 == 0
                                                                        value_578 = value_577
                                                                        if not value_577:
                                                                            value_579 = local_t2p_l73_0c46b7f83c_573
                                                                            value_580 = value_579.tag
                                                                            value_581 = value_580 == 1
                                                                            value_578 = value_581
                                                                        if value_578:
                                                                            value_583 = "значэнне"
                                                                            value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
                                                                            _stmt_stack[-1].append(value_584)
                                                                            value_582 = value_584
                                                                        else:
                                                                            value_585 = local_t2p_l73_0c46b7f83c_573
                                                                            value_582 = value_585
                                                                        value_586 = _roots.keep(value_582)
                                                                    value_587 = _Cell(value_586)
                                                                    _stmt_stack[-1].append(value_587)
                                                                    value_588 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_587)
                                                                    _stmt_stack[-1].append(value_588)
                                                                    value_589 = _Cell(value_588)
                                                                    _stmt_stack[-1].append(value_589)
                                                                    value_590 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_569, value_589)
                                                                    _stmt_stack[-1].append(value_590)
                                                                    value_591 = _Cell(value_590)
                                                                    _stmt_stack[-1].append(value_591)
                                                                    value_592 = " павінна "
                                                                    value_593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_592,))
                                                                    _stmt_stack[-1].append(value_593)
                                                                    value_594 = _Cell(value_593)
                                                                    _stmt_stack[-1].append(value_594)
                                                                    value_595 = local_t2p_l67_c324e1f797_432
                                                                    value_596 = _Cell(value_595)
                                                                    _stmt_stack[-1].append(value_596)
                                                                    value_597 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_596)
                                                                    _stmt_stack[-1].append(value_597)
                                                                    value_598 = _Cell(value_597)
                                                                    _stmt_stack[-1].append(value_598)
                                                                    value_599 = _Cell("verb")
                                                                    _stmt_stack[-1].append(value_599)
                                                                    value_600 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_598, value_599)
                                                                    _stmt_stack[-1].append(value_600)
                                                                    value_601 = _Cell(value_600)
                                                                    _stmt_stack[-1].append(value_601)
                                                                    value_602 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_601)
                                                                    _stmt_stack[-1].append(value_602)
                                                                    value_603 = _Cell(value_602)
                                                                    _stmt_stack[-1].append(value_603)
                                                                    value_604 = " "
                                                                    value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_604,))
                                                                    _stmt_stack[-1].append(value_605)
                                                                    value_606 = _Cell(value_605)
                                                                    _stmt_stack[-1].append(value_606)
                                                                    value_607 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_603, value_606)
                                                                    _stmt_stack[-1].append(value_607)
                                                                    value_608 = _Cell(value_607)
                                                                    _stmt_stack[-1].append(value_608)
                                                                    value_609 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_594, value_608)
                                                                    _stmt_stack[-1].append(value_609)
                                                                    value_610 = _Cell(value_609)
                                                                    _stmt_stack[-1].append(value_610)
                                                                    value_611 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_591, value_610)
                                                                    _stmt_stack[-1].append(value_611)
                                                                    value_612 = _Cell(value_611)
                                                                    _stmt_stack[-1].append(value_612)
                                                                    value_613 = local_t2p_l66_5e235f308e_428
                                                                    value_614 = _Cell(value_613)
                                                                    _stmt_stack[-1].append(value_614)
                                                                    value_615 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_614)
                                                                    _stmt_stack[-1].append(value_615)
                                                                    value_616 = _Cell(value_615)
                                                                    _stmt_stack[-1].append(value_616)
                                                                    value_617 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_616)
                                                                    _stmt_stack[-1].append(value_617)
                                                                    value_618 = _Cell(value_617)
                                                                    _stmt_stack[-1].append(value_618)
                                                                    value_619 = ""
                                                                    value_620 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_619,))
                                                                    _stmt_stack[-1].append(value_620)
                                                                    value_621 = _Cell(value_620)
                                                                    _stmt_stack[-1].append(value_621)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_622 = local_t2p_l42_cf6373f4d7_6.get()
                                                                            _stmt_stack[-1].append(value_622)
                                                                            value_623 = _Cell(value_622)
                                                                            _stmt_stack[-1].append(value_623)
                                                                            value_624 = _Cell("maximum")
                                                                            _stmt_stack[-1].append(value_624)
                                                                            value_625 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_623, value_624)
                                                                            _stmt_stack[-1].append(value_625)
                                                                            local_t2p_l74_dfd2936577_625 = value_625
                                                                            _roots.scopes[-1].append(local_t2p_l74_dfd2936577_625)
                                                                        with _roots.heap.statement_context:
                                                                            value_627 = local_t2p_l74_dfd2936577_625
                                                                            value_628 = _Cell(value_627)
                                                                            _stmt_stack[-1].append(value_628)
                                                                            value_629 = "toString"
                                                                            value_630 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_629,))
                                                                            _stmt_stack[-1].append(value_630)
                                                                            value_631 = _Cell(value_630)
                                                                            _stmt_stack[-1].append(value_631)
                                                                            value_632 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_628, value_631)
                                                                            _stmt_stack[-1].append(value_632)
                                                                            local_t2p_l75_8904cfc5f1_632 = value_632
                                                                            _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_632)
                                                                        with _roots.heap.statement_context:
                                                                            value_634 = local_t2p_l74_dfd2936577_625
                                                                            value_635 = _Cell(value_634)
                                                                            _stmt_stack[-1].append(value_635)
                                                                            value_636 = local_t2p_l75_8904cfc5f1_632
                                                                            value_637 = _Cell(value_636)
                                                                            _stmt_stack[-1].append(value_637)
                                                                            value_638 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_635, value_637)
                                                                            _stmt_stack[-1].append(value_638)
                                                                            local_t2p_l76_7abea40ec6_638 = value_638
                                                                            _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_638)
                                                                        value_640 = local_t2p_l76_7abea40ec6_638
                                                                        value_641 = _Cell(value_640)
                                                                        _stmt_stack[-1].append(value_641)
                                                                        value_642 = local_t2p_l74_dfd2936577_625
                                                                        value_643 = _Cell(value_642)
                                                                        _stmt_stack[-1].append(value_643)
                                                                        value_644 = local_t2p_l75_8904cfc5f1_632
                                                                        value_645 = _Cell(value_644)
                                                                        _stmt_stack[-1].append(value_645)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_646 = _Vector([], 0)
                                                                                local_t2p_l77_93acd82ba8_646 = _roots.bind(_Cell(value_646))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_648 = _roots.keep(local_t2p_l77_93acd82ba8_646)
                                                                            value_649 = value_648
                                                                        value_650 = _Cell(value_649)
                                                                        _stmt_stack[-1].append(value_650)
                                                                        value_651 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_641, value_643, value_645, value_650)
                                                                        _stmt_stack[-1].append(value_651)
                                                                        value_652 = value_651
                                                                    value_653 = _Cell(value_652)
                                                                    _stmt_stack[-1].append(value_653)
                                                                    value_654 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_653)
                                                                    _stmt_stack[-1].append(value_654)
                                                                    value_655 = _Cell(value_654)
                                                                    _stmt_stack[-1].append(value_655)
                                                                    value_656 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_621, value_655)
                                                                    _stmt_stack[-1].append(value_656)
                                                                    value_657 = _Cell(value_656)
                                                                    _stmt_stack[-1].append(value_657)
                                                                    value_658 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_618, value_657)
                                                                    _stmt_stack[-1].append(value_658)
                                                                    value_659 = _Cell(value_658)
                                                                    _stmt_stack[-1].append(value_659)
                                                                    value_660 = " "
                                                                    value_661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_660,))
                                                                    _stmt_stack[-1].append(value_661)
                                                                    value_662 = _Cell(value_661)
                                                                    _stmt_stack[-1].append(value_662)
                                                                    value_663 = local_t2p_l70_df915044d4_483
                                                                    value_664 = _Cell(value_663)
                                                                    _stmt_stack[-1].append(value_664)
                                                                    value_665 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_664)
                                                                    _stmt_stack[-1].append(value_665)
                                                                    value_666 = _Cell(value_665)
                                                                    _stmt_stack[-1].append(value_666)
                                                                    value_667 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_666)
                                                                    _stmt_stack[-1].append(value_667)
                                                                    value_668 = _Cell(value_667)
                                                                    _stmt_stack[-1].append(value_668)
                                                                    value_669 = ""
                                                                    value_670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_669,))
                                                                    _stmt_stack[-1].append(value_670)
                                                                    value_671 = _Cell(value_670)
                                                                    _stmt_stack[-1].append(value_671)
                                                                    value_672 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_668, value_671)
                                                                    _stmt_stack[-1].append(value_672)
                                                                    value_673 = _Cell(value_672)
                                                                    _stmt_stack[-1].append(value_673)
                                                                    value_674 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_662, value_673)
                                                                    _stmt_stack[-1].append(value_674)
                                                                    value_675 = _Cell(value_674)
                                                                    _stmt_stack[-1].append(value_675)
                                                                    value_676 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_659, value_675)
                                                                    _stmt_stack[-1].append(value_676)
                                                                    value_677 = _Cell(value_676)
                                                                    _stmt_stack[-1].append(value_677)
                                                                    value_678 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_612, value_677)
                                                                    _stmt_stack[-1].append(value_678)
                                                                    raise _Return(value_678)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_679 = "Занадта вялікі: чакалася, што "
                                                        value_680 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_679,))
                                                        _stmt_stack[-1].append(value_680)
                                                        value_681 = _Cell(value_680)
                                                        _stmt_stack[-1].append(value_681)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_682 = local_t2p_l42_cf6373f4d7_6.get()
                                                                _stmt_stack[-1].append(value_682)
                                                                value_683 = _Cell(value_682)
                                                                _stmt_stack[-1].append(value_683)
                                                                value_684 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_684)
                                                                value_685 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_683, value_684)
                                                                _stmt_stack[-1].append(value_685)
                                                                local_t2p_l78_74f2c69a00_685 = value_685
                                                                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_685)
                                                            value_687 = local_t2p_l78_74f2c69a00_685
                                                            value_688 = value_687.tag
                                                            value_689 = value_688 == 0
                                                            value_690 = value_689
                                                            if not value_689:
                                                                value_691 = local_t2p_l78_74f2c69a00_685
                                                                value_692 = value_691.tag
                                                                value_693 = value_692 == 1
                                                                value_690 = value_693
                                                            if value_690:
                                                                value_695 = "значэнне"
                                                                value_696 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_695,))
                                                                _stmt_stack[-1].append(value_696)
                                                                value_694 = value_696
                                                            else:
                                                                value_697 = local_t2p_l78_74f2c69a00_685
                                                                value_694 = value_697
                                                            value_698 = _roots.keep(value_694)
                                                        value_699 = _Cell(value_698)
                                                        _stmt_stack[-1].append(value_699)
                                                        value_700 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_699)
                                                        _stmt_stack[-1].append(value_700)
                                                        value_701 = _Cell(value_700)
                                                        _stmt_stack[-1].append(value_701)
                                                        value_702 = " павінна быць "
                                                        value_703 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_702,))
                                                        _stmt_stack[-1].append(value_703)
                                                        value_704 = _Cell(value_703)
                                                        _stmt_stack[-1].append(value_704)
                                                        value_705 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_701, value_704)
                                                        _stmt_stack[-1].append(value_705)
                                                        value_706 = _Cell(value_705)
                                                        _stmt_stack[-1].append(value_706)
                                                        value_707 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_681, value_706)
                                                        _stmt_stack[-1].append(value_707)
                                                        value_708 = _Cell(value_707)
                                                        _stmt_stack[-1].append(value_708)
                                                        value_709 = local_t2p_l66_5e235f308e_428
                                                        value_710 = _Cell(value_709)
                                                        _stmt_stack[-1].append(value_710)
                                                        value_711 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_710)
                                                        _stmt_stack[-1].append(value_711)
                                                        value_712 = _Cell(value_711)
                                                        _stmt_stack[-1].append(value_712)
                                                        value_713 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_712)
                                                        _stmt_stack[-1].append(value_713)
                                                        value_714 = _Cell(value_713)
                                                        _stmt_stack[-1].append(value_714)
                                                        value_715 = ""
                                                        value_716 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_715,))
                                                        _stmt_stack[-1].append(value_716)
                                                        value_717 = _Cell(value_716)
                                                        _stmt_stack[-1].append(value_717)
                                                        value_718 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_714, value_717)
                                                        _stmt_stack[-1].append(value_718)
                                                        value_719 = _Cell(value_718)
                                                        _stmt_stack[-1].append(value_719)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_720 = local_t2p_l42_cf6373f4d7_6.get()
                                                                _stmt_stack[-1].append(value_720)
                                                                value_721 = _Cell(value_720)
                                                                _stmt_stack[-1].append(value_721)
                                                                value_722 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_722)
                                                                value_723 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_721, value_722)
                                                                _stmt_stack[-1].append(value_723)
                                                                local_t2p_l79_e582939d8a_723 = value_723
                                                                _roots.scopes[-1].append(local_t2p_l79_e582939d8a_723)
                                                            with _roots.heap.statement_context:
                                                                value_725 = local_t2p_l79_e582939d8a_723
                                                                value_726 = _Cell(value_725)
                                                                _stmt_stack[-1].append(value_726)
                                                                value_727 = "toString"
                                                                value_728 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_727,))
                                                                _stmt_stack[-1].append(value_728)
                                                                value_729 = _Cell(value_728)
                                                                _stmt_stack[-1].append(value_729)
                                                                value_730 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_726, value_729)
                                                                _stmt_stack[-1].append(value_730)
                                                                local_t2p_l80_57d75c6e32_730 = value_730
                                                                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_730)
                                                            with _roots.heap.statement_context:
                                                                value_732 = local_t2p_l79_e582939d8a_723
                                                                value_733 = _Cell(value_732)
                                                                _stmt_stack[-1].append(value_733)
                                                                value_734 = local_t2p_l80_57d75c6e32_730
                                                                value_735 = _Cell(value_734)
                                                                _stmt_stack[-1].append(value_735)
                                                                value_736 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_733, value_735)
                                                                _stmt_stack[-1].append(value_736)
                                                                local_t2p_l81_ac80d6242e_736 = value_736
                                                                _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_736)
                                                            value_738 = local_t2p_l81_ac80d6242e_736
                                                            value_739 = _Cell(value_738)
                                                            _stmt_stack[-1].append(value_739)
                                                            value_740 = local_t2p_l79_e582939d8a_723
                                                            value_741 = _Cell(value_740)
                                                            _stmt_stack[-1].append(value_741)
                                                            value_742 = local_t2p_l80_57d75c6e32_730
                                                            value_743 = _Cell(value_742)
                                                            _stmt_stack[-1].append(value_743)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_744 = _Vector([], 0)
                                                                    local_t2p_l82_620cd159b2_744 = _roots.bind(_Cell(value_744))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_746 = _roots.keep(local_t2p_l82_620cd159b2_744)
                                                                value_747 = value_746
                                                            value_748 = _Cell(value_747)
                                                            _stmt_stack[-1].append(value_748)
                                                            value_749 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_739, value_741, value_743, value_748)
                                                            _stmt_stack[-1].append(value_749)
                                                            value_750 = value_749
                                                        value_751 = _Cell(value_750)
                                                        _stmt_stack[-1].append(value_751)
                                                        value_752 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_751)
                                                        _stmt_stack[-1].append(value_752)
                                                        value_753 = _Cell(value_752)
                                                        _stmt_stack[-1].append(value_753)
                                                        value_754 = ""
                                                        value_755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_754,))
                                                        _stmt_stack[-1].append(value_755)
                                                        value_756 = _Cell(value_755)
                                                        _stmt_stack[-1].append(value_756)
                                                        value_757 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_753, value_756)
                                                        _stmt_stack[-1].append(value_757)
                                                        value_758 = _Cell(value_757)
                                                        _stmt_stack[-1].append(value_758)
                                                        value_759 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_719, value_758)
                                                        _stmt_stack[-1].append(value_759)
                                                        value_760 = _Cell(value_759)
                                                        _stmt_stack[-1].append(value_760)
                                                        value_761 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_708, value_760)
                                                        _stmt_stack[-1].append(value_761)
                                                        raise _Return(value_761)
                                        value_425()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_762 = local_t2p_l44_98e87f3811_12
                                    value_763 = value_762 <= 3
                                    if value_763:
                                        def value_764():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_765 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_765)
                                                        value_766 = _Cell(False)
                                                        _stmt_stack[-1].append(value_766)
                                                        value_767 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_765, value_766)
                                                        _stmt_stack[-1].append(value_767)
                                                        local_t2p_l83_8862fa430a_767 = value_767
                                                        _roots.scopes[-1].append(local_t2p_l83_8862fa430a_767)
                                                    with _roots.heap.statement_context:
                                                        value_769 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_769)
                                                        value_770 = _Cell(False)
                                                        _stmt_stack[-1].append(value_770)
                                                        value_771 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_769, value_770)
                                                        _stmt_stack[-1].append(value_771)
                                                        local_t2p_l84_b80febd6a6_771 = value_771
                                                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_771)
                                                    with _roots.heap.statement_context:
                                                        value_773 = local_t2p_l83_8862fa430a_767
                                                        value_774 = _Cell(value_773)
                                                        _stmt_stack[-1].append(value_774)
                                                        value_775 = local_t2p_l42_cf6373f4d7_6.get()
                                                        _stmt_stack[-1].append(value_775)
                                                        value_776 = _Cell(value_775)
                                                        _stmt_stack[-1].append(value_776)
                                                        value_777 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_777)
                                                        value_778 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_776, value_777)
                                                        _stmt_stack[-1].append(value_778)
                                                        value_779 = _Cell(value_778)
                                                        _stmt_stack[-1].append(value_779)
                                                        value_780 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_779)
                                                        if value_780:
                                                            value_782 = ">="
                                                            value_783 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_782,))
                                                            _stmt_stack[-1].append(value_783)
                                                            value_781 = value_783
                                                        else:
                                                            value_784 = ">"
                                                            value_785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_784,))
                                                            _stmt_stack[-1].append(value_785)
                                                            value_781 = value_785
                                                        value_786 = _Cell(value_781)
                                                        _stmt_stack[-1].append(value_786)
                                                        value_787 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_774, value_786)
                                                    with _roots.heap.statement_context:
                                                        value_788 = local_t2p_l84_b80febd6a6_771
                                                        value_789 = _Cell(value_788)
                                                        _stmt_stack[-1].append(value_789)
                                                        value_790 = local_t2p_l36_817f2a98e4_0.get()
                                                        _stmt_stack[-1].append(value_790)
                                                        value_791 = _Cell(value_790)
                                                        _stmt_stack[-1].append(value_791)
                                                        value_792 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_791)
                                                        _stmt_stack[-1].append(value_792)
                                                        value_793 = _Cell(value_792)
                                                        _stmt_stack[-1].append(value_793)
                                                        value_794 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_794)
                                                        value_795 = _Cell(value_794)
                                                        _stmt_stack[-1].append(value_795)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_796 = local_t2p_l42_cf6373f4d7_6.get()
                                                                _stmt_stack[-1].append(value_796)
                                                                value_797 = _Cell(value_796)
                                                                _stmt_stack[-1].append(value_797)
                                                                value_798 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_798)
                                                                value_799 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_797, value_798)
                                                                _stmt_stack[-1].append(value_799)
                                                                value_800 = _Cell(value_799)
                                                                _stmt_stack[-1].append(value_800)
                                                                value_801 = _roots.keep(_Vector([value_800], 1))
                                                                local_t2p_l85_d19e62c43f_801 = _roots.bind(_Cell(value_801))
                                                            value_803 = _roots.keep(local_t2p_l85_d19e62c43f_801)
                                                            value_804 = value_803
                                                        value_805 = _Cell(value_804)
                                                        _stmt_stack[-1].append(value_805)
                                                        value_806 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_806)
                                                        value_807 = _Cell(True)
                                                        _stmt_stack[-1].append(value_807)
                                                        value_808 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_793, value_795, value_805, value_806, value_807)
                                                        _stmt_stack[-1].append(value_808)
                                                        value_809 = _Cell(value_808)
                                                        _stmt_stack[-1].append(value_809)
                                                        value_810 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_789, value_809)
                                                    with _roots.heap.statement_context:
                                                        value_811 = local_t2p_l84_b80febd6a6_771
                                                        value_812 = _Cell(value_811)
                                                        _stmt_stack[-1].append(value_812)
                                                        value_813 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_812)
                                                        _stmt_stack[-1].append(value_813)
                                                        value_814 = _Cell(value_813)
                                                        _stmt_stack[-1].append(value_814)
                                                        value_815 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_814)
                                                        if value_815:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_816 = _Cell("minValue")
                                                                    _stmt_stack[-1].append(value_816)
                                                                    value_817 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_817)
                                                                    value_818 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_816, value_817)
                                                                    _stmt_stack[-1].append(value_818)
                                                                    local_t2p_l86_e42fdd540d_818 = value_818
                                                                    _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_818)
                                                                with _roots.heap.statement_context:
                                                                    value_820 = _Cell("unit")
                                                                    _stmt_stack[-1].append(value_820)
                                                                    value_821 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_821)
                                                                    value_822 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_820, value_821)
                                                                    _stmt_stack[-1].append(value_822)
                                                                    local_t2p_l87_b8501ed3b0_822 = value_822
                                                                    _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_822)
                                                                with _roots.heap.statement_context:
                                                                    value_824 = local_t2p_l86_e42fdd540d_818
                                                                    value_825 = _Cell(value_824)
                                                                    _stmt_stack[-1].append(value_825)
                                                                    value_826 = _Cell("Number")
                                                                    _stmt_stack[-1].append(value_826)
                                                                    value_827 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_827)
                                                                    value_828 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_826, value_827)
                                                                    _stmt_stack[-1].append(value_828)
                                                                    value_829 = _Cell(value_828)
                                                                    _stmt_stack[-1].append(value_829)
                                                                    value_830 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_830)
                                                                    value_831 = _Cell(value_830)
                                                                    _stmt_stack[-1].append(value_831)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_832 = local_t2p_l42_cf6373f4d7_6.get()
                                                                            _stmt_stack[-1].append(value_832)
                                                                            value_833 = _Cell(value_832)
                                                                            _stmt_stack[-1].append(value_833)
                                                                            value_834 = _Cell("minimum")
                                                                            _stmt_stack[-1].append(value_834)
                                                                            value_835 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_833, value_834)
                                                                            _stmt_stack[-1].append(value_835)
                                                                            value_836 = _Cell(value_835)
                                                                            _stmt_stack[-1].append(value_836)
                                                                            value_837 = _roots.keep(_Vector([value_836], 1))
                                                                            local_t2p_l88_53a4f681e3_837 = _roots.bind(_Cell(value_837))
                                                                        value_839 = _roots.keep(local_t2p_l88_53a4f681e3_837)
                                                                        value_840 = value_839
                                                                    value_841 = _Cell(value_840)
                                                                    _stmt_stack[-1].append(value_841)
                                                                    value_842 = _Cell("Number")
                                                                    _stmt_stack[-1].append(value_842)
                                                                    value_843 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_843)
                                                                    value_844 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_829, value_831, value_841, value_842, value_843)
                                                                    _stmt_stack[-1].append(value_844)
                                                                    value_845 = _Cell(value_844)
                                                                    _stmt_stack[-1].append(value_845)
                                                                    value_846 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_825, value_845)
                                                                with _roots.heap.statement_context:
                                                                    value_847 = local_t2p_l87_b8501ed3b0_822
                                                                    value_848 = _Cell(value_847)
                                                                    _stmt_stack[-1].append(value_848)
                                                                    value_849 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_be_js:50")
                                                                    _stmt_stack[-1].append(value_849)
                                                                    value_850 = _Cell("getBelarusianPlural")
                                                                    _stmt_stack[-1].append(value_850)
                                                                    value_851 = _Cell(4.0)
                                                                    _stmt_stack[-1].append(value_851)
                                                                    value_852 = _Cell("function getBelarusianPlural(count, one, few, many) {\n    const absCount = Math.abs(count);\n    const lastDigit = absCount % 10;\n    const lastTwoDigits = absCount % 100;\n    if (lastTwoDigits >= 11 && lastTwoDigits <= 19) {\n        return many;\n    }\n    if (lastDigit === 1) {\n        return one;\n    }\n    if (lastDigit >= 2 && lastDigit <= 4) {\n        return few;\n    }\n    return many;\n}")
                                                                    _stmt_stack[-1].append(value_852)
                                                                    value_853 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_853)
                                                                    value_854 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_854)
                                                                    def value_855():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return fn____npm_cache_packages_e149b34141797f1bdf_4573bba669(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_855()
                                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4573bba669, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4573bba669), (state, ))
                                                                    value_856 = _roots.keep(value_855())
                                                                    value_857 = _Cell(value_856)
                                                                    _stmt_stack[-1].append(value_857)
                                                                    value_858 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_849, value_850, value_851, value_852, value_853, value_854, value_857)
                                                                    _stmt_stack[-1].append(value_858)
                                                                    value_859 = _Cell(value_858)
                                                                    _stmt_stack[-1].append(value_859)
                                                                    value_860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_860)
                                                                    value_861 = _Cell(value_860)
                                                                    _stmt_stack[-1].append(value_861)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_862 = local_t2p_l86_e42fdd540d_818
                                                                            value_863 = _Cell(value_862)
                                                                            _stmt_stack[-1].append(value_863)
                                                                            value_864 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_863)
                                                                            _stmt_stack[-1].append(value_864)
                                                                            value_865 = _Cell(value_864)
                                                                            _stmt_stack[-1].append(value_865)
                                                                            value_866 = local_t2p_l84_b80febd6a6_771
                                                                            value_867 = _Cell(value_866)
                                                                            _stmt_stack[-1].append(value_867)
                                                                            value_868 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_867)
                                                                            _stmt_stack[-1].append(value_868)
                                                                            value_869 = _Cell(value_868)
                                                                            _stmt_stack[-1].append(value_869)
                                                                            value_870 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_870)
                                                                            value_871 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_869, value_870)
                                                                            _stmt_stack[-1].append(value_871)
                                                                            value_872 = _Cell(value_871)
                                                                            _stmt_stack[-1].append(value_872)
                                                                            value_873 = _Cell("one")
                                                                            _stmt_stack[-1].append(value_873)
                                                                            value_874 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_872, value_873)
                                                                            _stmt_stack[-1].append(value_874)
                                                                            value_875 = _Cell(value_874)
                                                                            _stmt_stack[-1].append(value_875)
                                                                            value_876 = local_t2p_l84_b80febd6a6_771
                                                                            value_877 = _Cell(value_876)
                                                                            _stmt_stack[-1].append(value_877)
                                                                            value_878 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_877)
                                                                            _stmt_stack[-1].append(value_878)
                                                                            value_879 = _Cell(value_878)
                                                                            _stmt_stack[-1].append(value_879)
                                                                            value_880 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_880)
                                                                            value_881 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_879, value_880)
                                                                            _stmt_stack[-1].append(value_881)
                                                                            value_882 = _Cell(value_881)
                                                                            _stmt_stack[-1].append(value_882)
                                                                            value_883 = _Cell("few")
                                                                            _stmt_stack[-1].append(value_883)
                                                                            value_884 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_882, value_883)
                                                                            _stmt_stack[-1].append(value_884)
                                                                            value_885 = _Cell(value_884)
                                                                            _stmt_stack[-1].append(value_885)
                                                                            value_886 = local_t2p_l84_b80febd6a6_771
                                                                            value_887 = _Cell(value_886)
                                                                            _stmt_stack[-1].append(value_887)
                                                                            value_888 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_887)
                                                                            _stmt_stack[-1].append(value_888)
                                                                            value_889 = _Cell(value_888)
                                                                            _stmt_stack[-1].append(value_889)
                                                                            value_890 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_890)
                                                                            value_891 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_889, value_890)
                                                                            _stmt_stack[-1].append(value_891)
                                                                            value_892 = _Cell(value_891)
                                                                            _stmt_stack[-1].append(value_892)
                                                                            value_893 = _Cell("many")
                                                                            _stmt_stack[-1].append(value_893)
                                                                            value_894 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_892, value_893)
                                                                            _stmt_stack[-1].append(value_894)
                                                                            value_895 = _Cell(value_894)
                                                                            _stmt_stack[-1].append(value_895)
                                                                            value_896 = _roots.keep(_Vector([value_865, value_875, value_885, value_895], 4))
                                                                            local_t2p_l89_8ab40717a2_896 = _roots.bind(_Cell(value_896))
                                                                        value_898 = _roots.keep(local_t2p_l89_8ab40717a2_896)
                                                                        value_899 = value_898
                                                                    value_900 = _Cell(value_899)
                                                                    _stmt_stack[-1].append(value_900)
                                                                    value_901 = _Cell("getBelarusianPlural")
                                                                    _stmt_stack[-1].append(value_901)
                                                                    value_902 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_902)
                                                                    value_903 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_859, value_861, value_900, value_901, value_902)
                                                                    _stmt_stack[-1].append(value_903)
                                                                    value_904 = _Cell(value_903)
                                                                    _stmt_stack[-1].append(value_904)
                                                                    value_905 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_848, value_904)
                                                                with _roots.heap.statement_context:
                                                                    value_906 = "Занадта малы: чакалася, што "
                                                                    value_907 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_906,))
                                                                    _stmt_stack[-1].append(value_907)
                                                                    value_908 = _Cell(value_907)
                                                                    _stmt_stack[-1].append(value_908)
                                                                    value_909 = local_t2p_l42_cf6373f4d7_6.get()
                                                                    _stmt_stack[-1].append(value_909)
                                                                    value_910 = _Cell(value_909)
                                                                    _stmt_stack[-1].append(value_910)
                                                                    value_911 = _Cell("origin")
                                                                    _stmt_stack[-1].append(value_911)
                                                                    value_912 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_910, value_911)
                                                                    _stmt_stack[-1].append(value_912)
                                                                    value_913 = _Cell(value_912)
                                                                    _stmt_stack[-1].append(value_913)
                                                                    value_914 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_913)
                                                                    _stmt_stack[-1].append(value_914)
                                                                    value_915 = _Cell(value_914)
                                                                    _stmt_stack[-1].append(value_915)
                                                                    value_916 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_908, value_915)
                                                                    _stmt_stack[-1].append(value_916)
                                                                    value_917 = _Cell(value_916)
                                                                    _stmt_stack[-1].append(value_917)
                                                                    value_918 = " павінна "
                                                                    value_919 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_918,))
                                                                    _stmt_stack[-1].append(value_919)
                                                                    value_920 = _Cell(value_919)
                                                                    _stmt_stack[-1].append(value_920)
                                                                    value_921 = local_t2p_l84_b80febd6a6_771
                                                                    value_922 = _Cell(value_921)
                                                                    _stmt_stack[-1].append(value_922)
                                                                    value_923 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_922)
                                                                    _stmt_stack[-1].append(value_923)
                                                                    value_924 = _Cell(value_923)
                                                                    _stmt_stack[-1].append(value_924)
                                                                    value_925 = _Cell("verb")
                                                                    _stmt_stack[-1].append(value_925)
                                                                    value_926 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_924, value_925)
                                                                    _stmt_stack[-1].append(value_926)
                                                                    value_927 = _Cell(value_926)
                                                                    _stmt_stack[-1].append(value_927)
                                                                    value_928 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_927)
                                                                    _stmt_stack[-1].append(value_928)
                                                                    value_929 = _Cell(value_928)
                                                                    _stmt_stack[-1].append(value_929)
                                                                    value_930 = " "
                                                                    value_931 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_930,))
                                                                    _stmt_stack[-1].append(value_931)
                                                                    value_932 = _Cell(value_931)
                                                                    _stmt_stack[-1].append(value_932)
                                                                    value_933 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_929, value_932)
                                                                    _stmt_stack[-1].append(value_933)
                                                                    value_934 = _Cell(value_933)
                                                                    _stmt_stack[-1].append(value_934)
                                                                    value_935 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_920, value_934)
                                                                    _stmt_stack[-1].append(value_935)
                                                                    value_936 = _Cell(value_935)
                                                                    _stmt_stack[-1].append(value_936)
                                                                    value_937 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_917, value_936)
                                                                    _stmt_stack[-1].append(value_937)
                                                                    value_938 = _Cell(value_937)
                                                                    _stmt_stack[-1].append(value_938)
                                                                    value_939 = local_t2p_l83_8862fa430a_767
                                                                    value_940 = _Cell(value_939)
                                                                    _stmt_stack[-1].append(value_940)
                                                                    value_941 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_940)
                                                                    _stmt_stack[-1].append(value_941)
                                                                    value_942 = _Cell(value_941)
                                                                    _stmt_stack[-1].append(value_942)
                                                                    value_943 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_942)
                                                                    _stmt_stack[-1].append(value_943)
                                                                    value_944 = _Cell(value_943)
                                                                    _stmt_stack[-1].append(value_944)
                                                                    value_945 = ""
                                                                    value_946 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_945,))
                                                                    _stmt_stack[-1].append(value_946)
                                                                    value_947 = _Cell(value_946)
                                                                    _stmt_stack[-1].append(value_947)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_948 = local_t2p_l42_cf6373f4d7_6.get()
                                                                            _stmt_stack[-1].append(value_948)
                                                                            value_949 = _Cell(value_948)
                                                                            _stmt_stack[-1].append(value_949)
                                                                            value_950 = _Cell("minimum")
                                                                            _stmt_stack[-1].append(value_950)
                                                                            value_951 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_949, value_950)
                                                                            _stmt_stack[-1].append(value_951)
                                                                            local_t2p_l90_7eadb0def4_951 = value_951
                                                                            _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_951)
                                                                        with _roots.heap.statement_context:
                                                                            value_953 = local_t2p_l90_7eadb0def4_951
                                                                            value_954 = _Cell(value_953)
                                                                            _stmt_stack[-1].append(value_954)
                                                                            value_955 = "toString"
                                                                            value_956 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_955,))
                                                                            _stmt_stack[-1].append(value_956)
                                                                            value_957 = _Cell(value_956)
                                                                            _stmt_stack[-1].append(value_957)
                                                                            value_958 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_954, value_957)
                                                                            _stmt_stack[-1].append(value_958)
                                                                            local_t2p_l91_73f9084c56_958 = value_958
                                                                            _roots.scopes[-1].append(local_t2p_l91_73f9084c56_958)
                                                                        with _roots.heap.statement_context:
                                                                            value_960 = local_t2p_l90_7eadb0def4_951
                                                                            value_961 = _Cell(value_960)
                                                                            _stmt_stack[-1].append(value_961)
                                                                            value_962 = local_t2p_l91_73f9084c56_958
                                                                            value_963 = _Cell(value_962)
                                                                            _stmt_stack[-1].append(value_963)
                                                                            value_964 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_961, value_963)
                                                                            _stmt_stack[-1].append(value_964)
                                                                            local_t2p_l92_887e886a3b_964 = value_964
                                                                            _roots.scopes[-1].append(local_t2p_l92_887e886a3b_964)
                                                                        value_966 = local_t2p_l92_887e886a3b_964
                                                                        value_967 = _Cell(value_966)
                                                                        _stmt_stack[-1].append(value_967)
                                                                        value_968 = local_t2p_l90_7eadb0def4_951
                                                                        value_969 = _Cell(value_968)
                                                                        _stmt_stack[-1].append(value_969)
                                                                        value_970 = local_t2p_l91_73f9084c56_958
                                                                        value_971 = _Cell(value_970)
                                                                        _stmt_stack[-1].append(value_971)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_972 = _Vector([], 0)
                                                                                local_t2p_l93_bae8f70828_972 = _roots.bind(_Cell(value_972))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_974 = _roots.keep(local_t2p_l93_bae8f70828_972)
                                                                            value_975 = value_974
                                                                        value_976 = _Cell(value_975)
                                                                        _stmt_stack[-1].append(value_976)
                                                                        value_977 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_967, value_969, value_971, value_976)
                                                                        _stmt_stack[-1].append(value_977)
                                                                        value_978 = value_977
                                                                    value_979 = _Cell(value_978)
                                                                    _stmt_stack[-1].append(value_979)
                                                                    value_980 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_979)
                                                                    _stmt_stack[-1].append(value_980)
                                                                    value_981 = _Cell(value_980)
                                                                    _stmt_stack[-1].append(value_981)
                                                                    value_982 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_947, value_981)
                                                                    _stmt_stack[-1].append(value_982)
                                                                    value_983 = _Cell(value_982)
                                                                    _stmt_stack[-1].append(value_983)
                                                                    value_984 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_944, value_983)
                                                                    _stmt_stack[-1].append(value_984)
                                                                    value_985 = _Cell(value_984)
                                                                    _stmt_stack[-1].append(value_985)
                                                                    value_986 = " "
                                                                    value_987 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_986,))
                                                                    _stmt_stack[-1].append(value_987)
                                                                    value_988 = _Cell(value_987)
                                                                    _stmt_stack[-1].append(value_988)
                                                                    value_989 = local_t2p_l87_b8501ed3b0_822
                                                                    value_990 = _Cell(value_989)
                                                                    _stmt_stack[-1].append(value_990)
                                                                    value_991 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_990)
                                                                    _stmt_stack[-1].append(value_991)
                                                                    value_992 = _Cell(value_991)
                                                                    _stmt_stack[-1].append(value_992)
                                                                    value_993 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_992)
                                                                    _stmt_stack[-1].append(value_993)
                                                                    value_994 = _Cell(value_993)
                                                                    _stmt_stack[-1].append(value_994)
                                                                    value_995 = ""
                                                                    value_996 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_995,))
                                                                    _stmt_stack[-1].append(value_996)
                                                                    value_997 = _Cell(value_996)
                                                                    _stmt_stack[-1].append(value_997)
                                                                    value_998 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_994, value_997)
                                                                    _stmt_stack[-1].append(value_998)
                                                                    value_999 = _Cell(value_998)
                                                                    _stmt_stack[-1].append(value_999)
                                                                    value_1000 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_988, value_999)
                                                                    _stmt_stack[-1].append(value_1000)
                                                                    value_1001 = _Cell(value_1000)
                                                                    _stmt_stack[-1].append(value_1001)
                                                                    value_1002 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_985, value_1001)
                                                                    _stmt_stack[-1].append(value_1002)
                                                                    value_1003 = _Cell(value_1002)
                                                                    _stmt_stack[-1].append(value_1003)
                                                                    value_1004 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_938, value_1003)
                                                                    _stmt_stack[-1].append(value_1004)
                                                                    raise _Return(value_1004)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1005 = "Занадта малы: чакалася, што "
                                                        value_1006 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1005,))
                                                        _stmt_stack[-1].append(value_1006)
                                                        value_1007 = _Cell(value_1006)
                                                        _stmt_stack[-1].append(value_1007)
                                                        value_1008 = local_t2p_l42_cf6373f4d7_6.get()
                                                        _stmt_stack[-1].append(value_1008)
                                                        value_1009 = _Cell(value_1008)
                                                        _stmt_stack[-1].append(value_1009)
                                                        value_1010 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1010)
                                                        value_1011 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1009, value_1010)
                                                        _stmt_stack[-1].append(value_1011)
                                                        value_1012 = _Cell(value_1011)
                                                        _stmt_stack[-1].append(value_1012)
                                                        value_1013 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1012)
                                                        _stmt_stack[-1].append(value_1013)
                                                        value_1014 = _Cell(value_1013)
                                                        _stmt_stack[-1].append(value_1014)
                                                        value_1015 = " павінна быць "
                                                        value_1016 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1015,))
                                                        _stmt_stack[-1].append(value_1016)
                                                        value_1017 = _Cell(value_1016)
                                                        _stmt_stack[-1].append(value_1017)
                                                        value_1018 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1014, value_1017)
                                                        _stmt_stack[-1].append(value_1018)
                                                        value_1019 = _Cell(value_1018)
                                                        _stmt_stack[-1].append(value_1019)
                                                        value_1020 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1007, value_1019)
                                                        _stmt_stack[-1].append(value_1020)
                                                        value_1021 = _Cell(value_1020)
                                                        _stmt_stack[-1].append(value_1021)
                                                        value_1022 = local_t2p_l83_8862fa430a_767
                                                        value_1023 = _Cell(value_1022)
                                                        _stmt_stack[-1].append(value_1023)
                                                        value_1024 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1023)
                                                        _stmt_stack[-1].append(value_1024)
                                                        value_1025 = _Cell(value_1024)
                                                        _stmt_stack[-1].append(value_1025)
                                                        value_1026 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1025)
                                                        _stmt_stack[-1].append(value_1026)
                                                        value_1027 = _Cell(value_1026)
                                                        _stmt_stack[-1].append(value_1027)
                                                        value_1028 = ""
                                                        value_1029 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1028,))
                                                        _stmt_stack[-1].append(value_1029)
                                                        value_1030 = _Cell(value_1029)
                                                        _stmt_stack[-1].append(value_1030)
                                                        value_1031 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1027, value_1030)
                                                        _stmt_stack[-1].append(value_1031)
                                                        value_1032 = _Cell(value_1031)
                                                        _stmt_stack[-1].append(value_1032)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1033 = local_t2p_l42_cf6373f4d7_6.get()
                                                                _stmt_stack[-1].append(value_1033)
                                                                value_1034 = _Cell(value_1033)
                                                                _stmt_stack[-1].append(value_1034)
                                                                value_1035 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_1035)
                                                                value_1036 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1034, value_1035)
                                                                _stmt_stack[-1].append(value_1036)
                                                                local_t2p_l94_457d2acd90_1036 = value_1036
                                                                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_1036)
                                                            with _roots.heap.statement_context:
                                                                value_1038 = local_t2p_l94_457d2acd90_1036
                                                                value_1039 = _Cell(value_1038)
                                                                _stmt_stack[-1].append(value_1039)
                                                                value_1040 = "toString"
                                                                value_1041 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1040,))
                                                                _stmt_stack[-1].append(value_1041)
                                                                value_1042 = _Cell(value_1041)
                                                                _stmt_stack[-1].append(value_1042)
                                                                value_1043 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1039, value_1042)
                                                                _stmt_stack[-1].append(value_1043)
                                                                local_t2p_l95_83189293b8_1043 = value_1043
                                                                _roots.scopes[-1].append(local_t2p_l95_83189293b8_1043)
                                                            with _roots.heap.statement_context:
                                                                value_1045 = local_t2p_l94_457d2acd90_1036
                                                                value_1046 = _Cell(value_1045)
                                                                _stmt_stack[-1].append(value_1046)
                                                                value_1047 = local_t2p_l95_83189293b8_1043
                                                                value_1048 = _Cell(value_1047)
                                                                _stmt_stack[-1].append(value_1048)
                                                                value_1049 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1046, value_1048)
                                                                _stmt_stack[-1].append(value_1049)
                                                                local_t2p_l96_15cb31a92e_1049 = value_1049
                                                                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_1049)
                                                            value_1051 = local_t2p_l96_15cb31a92e_1049
                                                            value_1052 = _Cell(value_1051)
                                                            _stmt_stack[-1].append(value_1052)
                                                            value_1053 = local_t2p_l94_457d2acd90_1036
                                                            value_1054 = _Cell(value_1053)
                                                            _stmt_stack[-1].append(value_1054)
                                                            value_1055 = local_t2p_l95_83189293b8_1043
                                                            value_1056 = _Cell(value_1055)
                                                            _stmt_stack[-1].append(value_1056)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1057 = _Vector([], 0)
                                                                    local_t2p_l97_710aa6b62f_1057 = _roots.bind(_Cell(value_1057))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1059 = _roots.keep(local_t2p_l97_710aa6b62f_1057)
                                                                value_1060 = value_1059
                                                            value_1061 = _Cell(value_1060)
                                                            _stmt_stack[-1].append(value_1061)
                                                            value_1062 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1052, value_1054, value_1056, value_1061)
                                                            _stmt_stack[-1].append(value_1062)
                                                            value_1063 = value_1062
                                                        value_1064 = _Cell(value_1063)
                                                        _stmt_stack[-1].append(value_1064)
                                                        value_1065 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1064)
                                                        _stmt_stack[-1].append(value_1065)
                                                        value_1066 = _Cell(value_1065)
                                                        _stmt_stack[-1].append(value_1066)
                                                        value_1067 = ""
                                                        value_1068 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1067,))
                                                        _stmt_stack[-1].append(value_1068)
                                                        value_1069 = _Cell(value_1068)
                                                        _stmt_stack[-1].append(value_1069)
                                                        value_1070 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1066, value_1069)
                                                        _stmt_stack[-1].append(value_1070)
                                                        value_1071 = _Cell(value_1070)
                                                        _stmt_stack[-1].append(value_1071)
                                                        value_1072 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1032, value_1071)
                                                        _stmt_stack[-1].append(value_1072)
                                                        value_1073 = _Cell(value_1072)
                                                        _stmt_stack[-1].append(value_1073)
                                                        value_1074 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1021, value_1073)
                                                        _stmt_stack[-1].append(value_1074)
                                                        raise _Return(value_1074)
                                        value_764()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1075 = local_t2p_l44_98e87f3811_12
                                    value_1076 = value_1075 <= 4
                                    if value_1076:
                                        def value_1077():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1078 = _Cell("_issue")
                                                        _stmt_stack[-1].append(value_1078)
                                                        value_1079 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1079)
                                                        value_1080 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1078, value_1079)
                                                        _stmt_stack[-1].append(value_1080)
                                                        local_t2p_l98_fb80d8a83a_1080 = value_1080
                                                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_1080)
                                                    with _roots.heap.statement_context:
                                                        value_1082 = local_t2p_l98_fb80d8a83a_1080
                                                        value_1083 = _Cell(value_1082)
                                                        _stmt_stack[-1].append(value_1083)
                                                        value_1084 = local_t2p_l42_cf6373f4d7_6.get()
                                                        _stmt_stack[-1].append(value_1084)
                                                        value_1085 = _Cell(value_1084)
                                                        _stmt_stack[-1].append(value_1085)
                                                        value_1086 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1083, value_1085)
                                                    with _roots.heap.statement_context:
                                                        value_1087 = local_t2p_l98_fb80d8a83a_1080
                                                        value_1088 = _Cell(value_1087)
                                                        _stmt_stack[-1].append(value_1088)
                                                        value_1089 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1088)
                                                        _stmt_stack[-1].append(value_1089)
                                                        value_1090 = _Cell(value_1089)
                                                        _stmt_stack[-1].append(value_1090)
                                                        value_1091 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1091)
                                                        value_1092 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1090, value_1091)
                                                        _stmt_stack[-1].append(value_1092)
                                                        value_1093 = _Cell(value_1092)
                                                        _stmt_stack[-1].append(value_1093)
                                                        value_1094 = "starts_with"
                                                        value_1095 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1094,))
                                                        _stmt_stack[-1].append(value_1095)
                                                        value_1096 = _Cell(value_1095)
                                                        _stmt_stack[-1].append(value_1096)
                                                        value_1097 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1093, value_1096)
                                                        value_1098 = value_1097
                                                        value_1099 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1098,))
                                                        _stmt_stack[-1].append(value_1099)
                                                        value_1100 = _Cell(value_1099)
                                                        _stmt_stack[-1].append(value_1100)
                                                        value_1101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1100)
                                                        if value_1101:
                                                            with _roots.heap.statement_context:
                                                                value_1102 = "Няправільны радок: павінен пачынацца з \""
                                                                value_1103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1102,))
                                                                _stmt_stack[-1].append(value_1103)
                                                                value_1104 = _Cell(value_1103)
                                                                _stmt_stack[-1].append(value_1104)
                                                                value_1105 = local_t2p_l98_fb80d8a83a_1080
                                                                value_1106 = _Cell(value_1105)
                                                                _stmt_stack[-1].append(value_1106)
                                                                value_1107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1106)
                                                                _stmt_stack[-1].append(value_1107)
                                                                value_1108 = _Cell(value_1107)
                                                                _stmt_stack[-1].append(value_1108)
                                                                value_1109 = _Cell("prefix")
                                                                _stmt_stack[-1].append(value_1109)
                                                                value_1110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1108, value_1109)
                                                                _stmt_stack[-1].append(value_1110)
                                                                value_1111 = _Cell(value_1110)
                                                                _stmt_stack[-1].append(value_1111)
                                                                value_1112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1111)
                                                                _stmt_stack[-1].append(value_1112)
                                                                value_1113 = _Cell(value_1112)
                                                                _stmt_stack[-1].append(value_1113)
                                                                value_1114 = "\""
                                                                value_1115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1114,))
                                                                _stmt_stack[-1].append(value_1115)
                                                                value_1116 = _Cell(value_1115)
                                                                _stmt_stack[-1].append(value_1116)
                                                                value_1117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1113, value_1116)
                                                                _stmt_stack[-1].append(value_1117)
                                                                value_1118 = _Cell(value_1117)
                                                                _stmt_stack[-1].append(value_1118)
                                                                value_1119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1104, value_1118)
                                                                _stmt_stack[-1].append(value_1119)
                                                                raise _Return(value_1119)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1120 = local_t2p_l98_fb80d8a83a_1080
                                                        value_1121 = _Cell(value_1120)
                                                        _stmt_stack[-1].append(value_1121)
                                                        value_1122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1121)
                                                        _stmt_stack[-1].append(value_1122)
                                                        value_1123 = _Cell(value_1122)
                                                        _stmt_stack[-1].append(value_1123)
                                                        value_1124 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1124)
                                                        value_1125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1123, value_1124)
                                                        _stmt_stack[-1].append(value_1125)
                                                        value_1126 = _Cell(value_1125)
                                                        _stmt_stack[-1].append(value_1126)
                                                        value_1127 = "ends_with"
                                                        value_1128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1127,))
                                                        _stmt_stack[-1].append(value_1128)
                                                        value_1129 = _Cell(value_1128)
                                                        _stmt_stack[-1].append(value_1129)
                                                        value_1130 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1126, value_1129)
                                                        value_1131 = value_1130
                                                        value_1132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1131,))
                                                        _stmt_stack[-1].append(value_1132)
                                                        value_1133 = _Cell(value_1132)
                                                        _stmt_stack[-1].append(value_1133)
                                                        value_1134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1133)
                                                        if value_1134:
                                                            with _roots.heap.statement_context:
                                                                value_1135 = "Няправільны радок: павінен заканчвацца на \""
                                                                value_1136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1135,))
                                                                _stmt_stack[-1].append(value_1136)
                                                                value_1137 = _Cell(value_1136)
                                                                _stmt_stack[-1].append(value_1137)
                                                                value_1138 = local_t2p_l98_fb80d8a83a_1080
                                                                value_1139 = _Cell(value_1138)
                                                                _stmt_stack[-1].append(value_1139)
                                                                value_1140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1139)
                                                                _stmt_stack[-1].append(value_1140)
                                                                value_1141 = _Cell(value_1140)
                                                                _stmt_stack[-1].append(value_1141)
                                                                value_1142 = _Cell("suffix")
                                                                _stmt_stack[-1].append(value_1142)
                                                                value_1143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1141, value_1142)
                                                                _stmt_stack[-1].append(value_1143)
                                                                value_1144 = _Cell(value_1143)
                                                                _stmt_stack[-1].append(value_1144)
                                                                value_1145 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1144)
                                                                _stmt_stack[-1].append(value_1145)
                                                                value_1146 = _Cell(value_1145)
                                                                _stmt_stack[-1].append(value_1146)
                                                                value_1147 = "\""
                                                                value_1148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1147,))
                                                                _stmt_stack[-1].append(value_1148)
                                                                value_1149 = _Cell(value_1148)
                                                                _stmt_stack[-1].append(value_1149)
                                                                value_1150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1146, value_1149)
                                                                _stmt_stack[-1].append(value_1150)
                                                                value_1151 = _Cell(value_1150)
                                                                _stmt_stack[-1].append(value_1151)
                                                                value_1152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1137, value_1151)
                                                                _stmt_stack[-1].append(value_1152)
                                                                raise _Return(value_1152)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1153 = local_t2p_l98_fb80d8a83a_1080
                                                        value_1154 = _Cell(value_1153)
                                                        _stmt_stack[-1].append(value_1154)
                                                        value_1155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1154)
                                                        _stmt_stack[-1].append(value_1155)
                                                        value_1156 = _Cell(value_1155)
                                                        _stmt_stack[-1].append(value_1156)
                                                        value_1157 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1157)
                                                        value_1158 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1156, value_1157)
                                                        _stmt_stack[-1].append(value_1158)
                                                        value_1159 = _Cell(value_1158)
                                                        _stmt_stack[-1].append(value_1159)
                                                        value_1160 = "includes"
                                                        value_1161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1160,))
                                                        _stmt_stack[-1].append(value_1161)
                                                        value_1162 = _Cell(value_1161)
                                                        _stmt_stack[-1].append(value_1162)
                                                        value_1163 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1159, value_1162)
                                                        value_1164 = value_1163
                                                        value_1165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1164,))
                                                        _stmt_stack[-1].append(value_1165)
                                                        value_1166 = _Cell(value_1165)
                                                        _stmt_stack[-1].append(value_1166)
                                                        value_1167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1166)
                                                        if value_1167:
                                                            with _roots.heap.statement_context:
                                                                value_1168 = "Няправільны радок: павінен змяшчаць \""
                                                                value_1169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1168,))
                                                                _stmt_stack[-1].append(value_1169)
                                                                value_1170 = _Cell(value_1169)
                                                                _stmt_stack[-1].append(value_1170)
                                                                value_1171 = local_t2p_l98_fb80d8a83a_1080
                                                                value_1172 = _Cell(value_1171)
                                                                _stmt_stack[-1].append(value_1172)
                                                                value_1173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1172)
                                                                _stmt_stack[-1].append(value_1173)
                                                                value_1174 = _Cell(value_1173)
                                                                _stmt_stack[-1].append(value_1174)
                                                                value_1175 = _Cell("includes")
                                                                _stmt_stack[-1].append(value_1175)
                                                                value_1176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1174, value_1175)
                                                                _stmt_stack[-1].append(value_1176)
                                                                value_1177 = _Cell(value_1176)
                                                                _stmt_stack[-1].append(value_1177)
                                                                value_1178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1177)
                                                                _stmt_stack[-1].append(value_1178)
                                                                value_1179 = _Cell(value_1178)
                                                                _stmt_stack[-1].append(value_1179)
                                                                value_1180 = "\""
                                                                value_1181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1180,))
                                                                _stmt_stack[-1].append(value_1181)
                                                                value_1182 = _Cell(value_1181)
                                                                _stmt_stack[-1].append(value_1182)
                                                                value_1183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1179, value_1182)
                                                                _stmt_stack[-1].append(value_1183)
                                                                value_1184 = _Cell(value_1183)
                                                                _stmt_stack[-1].append(value_1184)
                                                                value_1185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1170, value_1184)
                                                                _stmt_stack[-1].append(value_1185)
                                                                raise _Return(value_1185)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1186 = local_t2p_l98_fb80d8a83a_1080
                                                        value_1187 = _Cell(value_1186)
                                                        _stmt_stack[-1].append(value_1187)
                                                        value_1188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1187)
                                                        _stmt_stack[-1].append(value_1188)
                                                        value_1189 = _Cell(value_1188)
                                                        _stmt_stack[-1].append(value_1189)
                                                        value_1190 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1190)
                                                        value_1191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1189, value_1190)
                                                        _stmt_stack[-1].append(value_1191)
                                                        value_1192 = _Cell(value_1191)
                                                        _stmt_stack[-1].append(value_1192)
                                                        value_1193 = "regex"
                                                        value_1194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1193,))
                                                        _stmt_stack[-1].append(value_1194)
                                                        value_1195 = _Cell(value_1194)
                                                        _stmt_stack[-1].append(value_1195)
                                                        value_1196 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1192, value_1195)
                                                        value_1197 = value_1196
                                                        value_1198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1197,))
                                                        _stmt_stack[-1].append(value_1198)
                                                        value_1199 = _Cell(value_1198)
                                                        _stmt_stack[-1].append(value_1199)
                                                        value_1200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1199)
                                                        if value_1200:
                                                            with _roots.heap.statement_context:
                                                                value_1201 = "Няправільны радок: павінен адпавядаць шаблону "
                                                                value_1202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1201,))
                                                                _stmt_stack[-1].append(value_1202)
                                                                value_1203 = _Cell(value_1202)
                                                                _stmt_stack[-1].append(value_1203)
                                                                value_1204 = local_t2p_l98_fb80d8a83a_1080
                                                                value_1205 = _Cell(value_1204)
                                                                _stmt_stack[-1].append(value_1205)
                                                                value_1206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1205)
                                                                _stmt_stack[-1].append(value_1206)
                                                                value_1207 = _Cell(value_1206)
                                                                _stmt_stack[-1].append(value_1207)
                                                                value_1208 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_1208)
                                                                value_1209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1207, value_1208)
                                                                _stmt_stack[-1].append(value_1209)
                                                                value_1210 = _Cell(value_1209)
                                                                _stmt_stack[-1].append(value_1210)
                                                                value_1211 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1210)
                                                                _stmt_stack[-1].append(value_1211)
                                                                value_1212 = _Cell(value_1211)
                                                                _stmt_stack[-1].append(value_1212)
                                                                value_1213 = ""
                                                                value_1214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1213,))
                                                                _stmt_stack[-1].append(value_1214)
                                                                value_1215 = _Cell(value_1214)
                                                                _stmt_stack[-1].append(value_1215)
                                                                value_1216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1212, value_1215)
                                                                _stmt_stack[-1].append(value_1216)
                                                                value_1217 = _Cell(value_1216)
                                                                _stmt_stack[-1].append(value_1217)
                                                                value_1218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1203, value_1217)
                                                                _stmt_stack[-1].append(value_1218)
                                                                raise _Return(value_1218)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1219 = "Няправільны "
                                                        value_1220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1219,))
                                                        _stmt_stack[-1].append(value_1220)
                                                        value_1221 = _Cell(value_1220)
                                                        _stmt_stack[-1].append(value_1221)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1222 = local_t2p_l37_91a9f6584d_1.get()
                                                                _stmt_stack[-1].append(value_1222)
                                                                value_1223 = _Cell(value_1222)
                                                                _stmt_stack[-1].append(value_1223)
                                                                value_1224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1223)
                                                                _stmt_stack[-1].append(value_1224)
                                                                value_1225 = _Cell(value_1224)
                                                                _stmt_stack[-1].append(value_1225)
                                                                value_1226 = local_t2p_l98_fb80d8a83a_1080
                                                                value_1227 = _Cell(value_1226)
                                                                _stmt_stack[-1].append(value_1227)
                                                                value_1228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1227)
                                                                _stmt_stack[-1].append(value_1228)
                                                                value_1229 = _Cell(value_1228)
                                                                _stmt_stack[-1].append(value_1229)
                                                                value_1230 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1230)
                                                                value_1231 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1229, value_1230)
                                                                _stmt_stack[-1].append(value_1231)
                                                                value_1232 = _Cell(value_1231)
                                                                _stmt_stack[-1].append(value_1232)
                                                                value_1233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1225, value_1232)
                                                                _stmt_stack[-1].append(value_1233)
                                                                local_t2p_l99_92f082e013_1233 = value_1233
                                                                _roots.scopes[-1].append(local_t2p_l99_92f082e013_1233)
                                                            value_1235 = local_t2p_l99_92f082e013_1233
                                                            value_1236 = value_1235.tag
                                                            value_1237 = value_1236 == 0
                                                            value_1238 = value_1237
                                                            if not value_1237:
                                                                value_1239 = local_t2p_l99_92f082e013_1233
                                                                value_1240 = value_1239.tag
                                                                value_1241 = value_1240 == 1
                                                                value_1238 = value_1241
                                                            if value_1238:
                                                                value_1243 = local_t2p_l42_cf6373f4d7_6.get()
                                                                _stmt_stack[-1].append(value_1243)
                                                                value_1244 = _Cell(value_1243)
                                                                _stmt_stack[-1].append(value_1244)
                                                                value_1245 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1245)
                                                                value_1246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1244, value_1245)
                                                                _stmt_stack[-1].append(value_1246)
                                                                value_1242 = value_1246
                                                            else:
                                                                value_1247 = local_t2p_l99_92f082e013_1233
                                                                value_1242 = value_1247
                                                            value_1248 = _roots.keep(value_1242)
                                                        value_1249 = _Cell(value_1248)
                                                        _stmt_stack[-1].append(value_1249)
                                                        value_1250 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1249)
                                                        _stmt_stack[-1].append(value_1250)
                                                        value_1251 = _Cell(value_1250)
                                                        _stmt_stack[-1].append(value_1251)
                                                        value_1252 = ""
                                                        value_1253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1252,))
                                                        _stmt_stack[-1].append(value_1253)
                                                        value_1254 = _Cell(value_1253)
                                                        _stmt_stack[-1].append(value_1254)
                                                        value_1255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1251, value_1254)
                                                        _stmt_stack[-1].append(value_1255)
                                                        value_1256 = _Cell(value_1255)
                                                        _stmt_stack[-1].append(value_1256)
                                                        value_1257 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1221, value_1256)
                                                        _stmt_stack[-1].append(value_1257)
                                                        raise _Return(value_1257)
                                        value_1077()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1258 = local_t2p_l44_98e87f3811_12
                                    value_1259 = value_1258 <= 5
                                    if value_1259:
                                        def value_1260():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1261 = "Няправільны лік: павінен быць кратным "
                                                value_1262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1261,))
                                                _stmt_stack[-1].append(value_1262)
                                                value_1263 = _Cell(value_1262)
                                                _stmt_stack[-1].append(value_1263)
                                                value_1264 = local_t2p_l42_cf6373f4d7_6.get()
                                                _stmt_stack[-1].append(value_1264)
                                                value_1265 = _Cell(value_1264)
                                                _stmt_stack[-1].append(value_1265)
                                                value_1266 = _Cell("divisor")
                                                _stmt_stack[-1].append(value_1266)
                                                value_1267 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1265, value_1266)
                                                _stmt_stack[-1].append(value_1267)
                                                value_1268 = _Cell(value_1267)
                                                _stmt_stack[-1].append(value_1268)
                                                value_1269 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1268)
                                                _stmt_stack[-1].append(value_1269)
                                                value_1270 = _Cell(value_1269)
                                                _stmt_stack[-1].append(value_1270)
                                                value_1271 = ""
                                                value_1272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1271,))
                                                _stmt_stack[-1].append(value_1272)
                                                value_1273 = _Cell(value_1272)
                                                _stmt_stack[-1].append(value_1273)
                                                value_1274 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1270, value_1273)
                                                _stmt_stack[-1].append(value_1274)
                                                value_1275 = _Cell(value_1274)
                                                _stmt_stack[-1].append(value_1275)
                                                value_1276 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1263, value_1275)
                                                _stmt_stack[-1].append(value_1276)
                                                raise _Return(value_1276)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1260()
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
                                    value_1277 = local_t2p_l44_98e87f3811_12
                                    value_1278 = value_1277 <= 6
                                    if value_1278:
                                        def value_1279():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            with _roots.heap.statement_context:
                                                value_1280 = "Нераспазнаны "
                                                value_1281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1280,))
                                                _stmt_stack[-1].append(value_1281)
                                                value_1282 = _Cell(value_1281)
                                                _stmt_stack[-1].append(value_1282)
                                                value_1283 = local_t2p_l42_cf6373f4d7_6.get()
                                                _stmt_stack[-1].append(value_1283)
                                                value_1284 = _Cell(value_1283)
                                                _stmt_stack[-1].append(value_1284)
                                                value_1285 = _Cell("keys")
                                                _stmt_stack[-1].append(value_1285)
                                                value_1286 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1284, value_1285)
                                                _stmt_stack[-1].append(value_1286)
                                                value_1287 = _Cell(value_1286)
                                                _stmt_stack[-1].append(value_1287)
                                                value_1288 = _Cell("length")
                                                _stmt_stack[-1].append(value_1288)
                                                value_1289 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1287, value_1288)
                                                _stmt_stack[-1].append(value_1289)
                                                value_1290 = _Cell(value_1289)
                                                _stmt_stack[-1].append(value_1290)
                                                value_1291 = 1.0
                                                value_1292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1291,))
                                                _stmt_stack[-1].append(value_1292)
                                                value_1293 = _Cell(value_1292)
                                                _stmt_stack[-1].append(value_1293)
                                                value_1294 = _Cell("Gt")
                                                _stmt_stack[-1].append(value_1294)
                                                value_1295 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1290, value_1293, value_1294)
                                                value_1296 = value_1295
                                                value_1297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1296,))
                                                _stmt_stack[-1].append(value_1297)
                                                value_1298 = _Cell(value_1297)
                                                _stmt_stack[-1].append(value_1298)
                                                value_1299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1298)
                                                if value_1299:
                                                    value_1301 = "ключы"
                                                    value_1302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1301,))
                                                    _stmt_stack[-1].append(value_1302)
                                                    value_1300 = value_1302
                                                else:
                                                    value_1303 = "ключ"
                                                    value_1304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1303,))
                                                    _stmt_stack[-1].append(value_1304)
                                                    value_1300 = value_1304
                                                value_1305 = _Cell(value_1300)
                                                _stmt_stack[-1].append(value_1305)
                                                value_1306 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1305)
                                                _stmt_stack[-1].append(value_1306)
                                                value_1307 = _Cell(value_1306)
                                                _stmt_stack[-1].append(value_1307)
                                                value_1308 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1282, value_1307)
                                                _stmt_stack[-1].append(value_1308)
                                                value_1309 = _Cell(value_1308)
                                                _stmt_stack[-1].append(value_1309)
                                                value_1310 = ": "
                                                value_1311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1310,))
                                                _stmt_stack[-1].append(value_1311)
                                                value_1312 = _Cell(value_1311)
                                                _stmt_stack[-1].append(value_1312)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1313 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_1313)
                                                        value_1314 = _Cell(value_1313)
                                                        _stmt_stack[-1].append(value_1314)
                                                        value_1315 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1314)
                                                        _stmt_stack[-1].append(value_1315)
                                                        local_t2p_l100_b145b592de_1315 = value_1315
                                                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_1315)
                                                    with _roots.heap.statement_context:
                                                        value_1317 = local_t2p_l100_b145b592de_1315
                                                        value_1318 = _Cell(value_1317)
                                                        _stmt_stack[-1].append(value_1318)
                                                        value_1319 = "joinValues"
                                                        value_1320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1319,))
                                                        _stmt_stack[-1].append(value_1320)
                                                        value_1321 = _Cell(value_1320)
                                                        _stmt_stack[-1].append(value_1321)
                                                        value_1322 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1318, value_1321)
                                                        _stmt_stack[-1].append(value_1322)
                                                        local_t2p_l101_11840e347f_1322 = value_1322
                                                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_1322)
                                                    with _roots.heap.statement_context:
                                                        value_1324 = local_t2p_l100_b145b592de_1315
                                                        value_1325 = _Cell(value_1324)
                                                        _stmt_stack[-1].append(value_1325)
                                                        value_1326 = local_t2p_l101_11840e347f_1322
                                                        value_1327 = _Cell(value_1326)
                                                        _stmt_stack[-1].append(value_1327)
                                                        value_1328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1325, value_1327)
                                                        _stmt_stack[-1].append(value_1328)
                                                        local_t2p_l102_cfdbf1cea5_1328 = value_1328
                                                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_1328)
                                                    value_1330 = local_t2p_l102_cfdbf1cea5_1328
                                                    value_1331 = _Cell(value_1330)
                                                    _stmt_stack[-1].append(value_1331)
                                                    value_1332 = local_t2p_l100_b145b592de_1315
                                                    value_1333 = _Cell(value_1332)
                                                    _stmt_stack[-1].append(value_1333)
                                                    value_1334 = local_t2p_l101_11840e347f_1322
                                                    value_1335 = _Cell(value_1334)
                                                    _stmt_stack[-1].append(value_1335)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1336 = local_t2p_l42_cf6373f4d7_6.get()
                                                            _stmt_stack[-1].append(value_1336)
                                                            value_1337 = _Cell(value_1336)
                                                            _stmt_stack[-1].append(value_1337)
                                                            value_1338 = _Cell("keys")
                                                            _stmt_stack[-1].append(value_1338)
                                                            value_1339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1337, value_1338)
                                                            _stmt_stack[-1].append(value_1339)
                                                            value_1340 = _Cell(value_1339)
                                                            _stmt_stack[-1].append(value_1340)
                                                            value_1341 = ", "
                                                            value_1342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1341,))
                                                            _stmt_stack[-1].append(value_1342)
                                                            value_1343 = _Cell(value_1342)
                                                            _stmt_stack[-1].append(value_1343)
                                                            value_1344 = _roots.keep(_Vector([value_1340, value_1343], 2))
                                                            local_t2p_l103_c6600a5705_1344 = _roots.bind(_Cell(value_1344))
                                                        value_1346 = _roots.keep(local_t2p_l103_c6600a5705_1344)
                                                        value_1347 = value_1346
                                                    value_1348 = _Cell(value_1347)
                                                    _stmt_stack[-1].append(value_1348)
                                                    value_1349 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1331, value_1333, value_1335, value_1348)
                                                    _stmt_stack[-1].append(value_1349)
                                                    value_1350 = value_1349
                                                value_1351 = _Cell(value_1350)
                                                _stmt_stack[-1].append(value_1351)
                                                value_1352 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1351)
                                                _stmt_stack[-1].append(value_1352)
                                                value_1353 = _Cell(value_1352)
                                                _stmt_stack[-1].append(value_1353)
                                                value_1354 = ""
                                                value_1355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1354,))
                                                _stmt_stack[-1].append(value_1355)
                                                value_1356 = _Cell(value_1355)
                                                _stmt_stack[-1].append(value_1356)
                                                value_1357 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1353, value_1356)
                                                _stmt_stack[-1].append(value_1357)
                                                value_1358 = _Cell(value_1357)
                                                _stmt_stack[-1].append(value_1358)
                                                value_1359 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1312, value_1358)
                                                _stmt_stack[-1].append(value_1359)
                                                value_1360 = _Cell(value_1359)
                                                _stmt_stack[-1].append(value_1360)
                                                value_1361 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1309, value_1360)
                                                _stmt_stack[-1].append(value_1361)
                                                raise _Return(value_1361)
                                        value_1279()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1362 = local_t2p_l44_98e87f3811_12
                                    value_1363 = value_1362 <= 7
                                    if value_1363:
                                        def value_1364():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1365 = "Няправільны ключ у "
                                                value_1366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1365,))
                                                _stmt_stack[-1].append(value_1366)
                                                value_1367 = _Cell(value_1366)
                                                _stmt_stack[-1].append(value_1367)
                                                value_1368 = local_t2p_l42_cf6373f4d7_6.get()
                                                _stmt_stack[-1].append(value_1368)
                                                value_1369 = _Cell(value_1368)
                                                _stmt_stack[-1].append(value_1369)
                                                value_1370 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1370)
                                                value_1371 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1369, value_1370)
                                                _stmt_stack[-1].append(value_1371)
                                                value_1372 = _Cell(value_1371)
                                                _stmt_stack[-1].append(value_1372)
                                                value_1373 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1372)
                                                _stmt_stack[-1].append(value_1373)
                                                value_1374 = _Cell(value_1373)
                                                _stmt_stack[-1].append(value_1374)
                                                value_1375 = ""
                                                value_1376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1375,))
                                                _stmt_stack[-1].append(value_1376)
                                                value_1377 = _Cell(value_1376)
                                                _stmt_stack[-1].append(value_1377)
                                                value_1378 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1374, value_1377)
                                                _stmt_stack[-1].append(value_1378)
                                                value_1379 = _Cell(value_1378)
                                                _stmt_stack[-1].append(value_1379)
                                                value_1380 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1367, value_1379)
                                                _stmt_stack[-1].append(value_1380)
                                                raise _Return(value_1380)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1364()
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
                                    value_1381 = local_t2p_l44_98e87f3811_12
                                    value_1382 = value_1381 <= 8
                                    if value_1382:
                                        def value_1383():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1384 = "Няправільны ўвод"
                                                value_1385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1384,))
                                                _stmt_stack[-1].append(value_1385)
                                                raise _Return(value_1385)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1383()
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
                                    value_1386 = local_t2p_l44_98e87f3811_12
                                    value_1387 = value_1386 <= 9
                                    if value_1387:
                                        def value_1388():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1389 = "Няправільнае значэнне ў "
                                                value_1390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1389,))
                                                _stmt_stack[-1].append(value_1390)
                                                value_1391 = _Cell(value_1390)
                                                _stmt_stack[-1].append(value_1391)
                                                value_1392 = local_t2p_l42_cf6373f4d7_6.get()
                                                _stmt_stack[-1].append(value_1392)
                                                value_1393 = _Cell(value_1392)
                                                _stmt_stack[-1].append(value_1393)
                                                value_1394 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1394)
                                                value_1395 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1393, value_1394)
                                                _stmt_stack[-1].append(value_1395)
                                                value_1396 = _Cell(value_1395)
                                                _stmt_stack[-1].append(value_1396)
                                                value_1397 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1396)
                                                _stmt_stack[-1].append(value_1397)
                                                value_1398 = _Cell(value_1397)
                                                _stmt_stack[-1].append(value_1398)
                                                value_1399 = ""
                                                value_1400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1399,))
                                                _stmt_stack[-1].append(value_1400)
                                                value_1401 = _Cell(value_1400)
                                                _stmt_stack[-1].append(value_1401)
                                                value_1402 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1398, value_1401)
                                                _stmt_stack[-1].append(value_1402)
                                                value_1403 = _Cell(value_1402)
                                                _stmt_stack[-1].append(value_1403)
                                                value_1404 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1391, value_1403)
                                                _stmt_stack[-1].append(value_1404)
                                                raise _Return(value_1404)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1388()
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
                                    value_1405 = local_t2p_l44_98e87f3811_12
                                    value_1406 = value_1405 <= 10
                                    if value_1406:
                                        def value_1407():
                                            nonlocal local_t2p_l44_98e87f3811_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1408 = "Няправільны ўвод"
                                                value_1409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1408,))
                                                _stmt_stack[-1].append(value_1409)
                                                raise _Return(value_1409)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1407()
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
                            except _Thrown as value_15:
                                if value_15.type_key == "_exception_8441d1e5de91be":
                                    with _roots.heap.scope_context:
                                        local_t2p_l104_7e36effbcb_1409 = _roots.bind(_Cell(value_15.value))
                                else:
                                    raise
                        except BaseException as value_15:
                            value_14 = value_15
                        if not isinstance(value_14, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_14):
                                    pass
                            except BaseException as value_15:
                                value_14 = value_15
                        if value_14 is not None:
                            raise value_14
            _stmt_stack.append([])
            try:
                value_1411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1411)
                raise _Return(value_1411)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bd6bc1ba10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bd6bc1ba10(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, local_t2p_l109_9cb708f1bd_4, local_t2p_l110_ea352cdc7a_5, local_t2p_l111_90fcc95819_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bd6bc1ba10"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd6bc1ba10, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd6bc1ba10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd6bc1ba10 = True
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, local_t2p_l109_9cb708f1bd_4, local_t2p_l110_ea352cdc7a_5, local_t2p_l111_90fcc95819_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l105_94afa48e74_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l106_ce297db04e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l107_4e12ac27c8_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l111_90fcc95819_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l108_d9cd7b3475_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l109_9cb708f1bd_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l111_90fcc95819_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn____npm_cache_packages_e149b34141797f1bdf_4441b088b4(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_11ecd07123 = False
def fn____npm_cache_packages_e149b34141797f1bdf_11ecd07123(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_11ecd07123"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_11ecd07123, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_11ecd07123:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_11ecd07123 = True
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("getSizing")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l115_7d3eede67d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l115_7d3eede67d_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("Sizable")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l116_1b5eaeac14_15 = value_15
                _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("FormatDictionary")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l117_eddef7ff3e_19 = value_19
                _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("TypeDictionary")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l118_0f6ac37989_23 = value_23
                _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l115_7d3eede67d_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("getSizing")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l116_1b5eaeac14_15
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_53f6abe1b2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_53f6abe1b2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_53f6abe1b2), (state, capture0,))
                value_37 = _roots.keep(value_34(value_33))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_27, value_28, value_29, value_30, value_31, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l116_1b5eaeac14_15
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l119_ee62bc8e3f_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l119_ee62bc8e3f_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("string")
                        _stmt_stack[-1].append(value_48)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l120_83e9545801_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l120_83e9545801_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l120_83e9545801_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("unit")
                                _stmt_stack[-1].append(value_53)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_54)
                                        local_t2p_l121_e79894b9e9_54 = value_54
                                        _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_54)
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l121_e79894b9e9_54
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell("one")
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = "сімвал"
                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_57, value_58, value_61)
                                    with _roots.heap.statement_context:
                                        value_63 = local_t2p_l121_e79894b9e9_54
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell("few")
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = "сімвалы"
                                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_64, value_65, value_68)
                                    with _roots.heap.statement_context:
                                        value_70 = local_t2p_l121_e79894b9e9_54
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell("many")
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = "сімвалаў"
                                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_71, value_72, value_75)
                                    value_77 = local_t2p_l121_e79894b9e9_54
                                    value_78 = value_77
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_52, value_53, value_79)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_81 = local_t2p_l120_83e9545801_49
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell("verb")
                                _stmt_stack[-1].append(value_83)
                                value_84 = "мець"
                                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_82, value_83, value_86)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = local_t2p_l120_83e9545801_49
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_47, value_48, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l119_ee62bc8e3f_44
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("array")
                        _stmt_stack[-1].append(value_94)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l122_6062ad4e09_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_95)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l122_6062ad4e09_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell("unit")
                                _stmt_stack[-1].append(value_99)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_100)
                                        local_t2p_l123_b768544202_100 = value_100
                                        _roots.scopes[-1].append(local_t2p_l123_b768544202_100)
                                    with _roots.heap.statement_context:
                                        value_102 = local_t2p_l123_b768544202_100
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell("one")
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = "элемент"
                                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_103, value_104, value_107)
                                    with _roots.heap.statement_context:
                                        value_109 = local_t2p_l123_b768544202_100
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell("few")
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = "элементы"
                                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_110, value_111, value_114)
                                    with _roots.heap.statement_context:
                                        value_116 = local_t2p_l123_b768544202_100
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _Cell("many")
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = "элементаў"
                                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_117, value_118, value_121)
                                    value_123 = local_t2p_l123_b768544202_100
                                    value_124 = value_123
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_98, value_99, value_125)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_127 = local_t2p_l122_6062ad4e09_95
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell("verb")
                                _stmt_stack[-1].append(value_129)
                                value_130 = "мець"
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_128, value_129, value_132)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_134 = local_t2p_l122_6062ad4e09_95
                            value_135 = value_134
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_93, value_94, value_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l119_ee62bc8e3f_44
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("set")
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_141 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_141)
                                local_t2p_l124_90f030d837_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l124_90f030d837_141)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l124_90f030d837_141
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell("unit")
                                _stmt_stack[-1].append(value_145)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_146)
                                        local_t2p_l125_dfc203f750_146 = value_146
                                        _roots.scopes[-1].append(local_t2p_l125_dfc203f750_146)
                                    with _roots.heap.statement_context:
                                        value_148 = local_t2p_l125_dfc203f750_146
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _Cell("one")
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = "элемент"
                                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _Cell(value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_149, value_150, value_153)
                                    with _roots.heap.statement_context:
                                        value_155 = local_t2p_l125_dfc203f750_146
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _Cell("few")
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = "элементы"
                                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_156, value_157, value_160)
                                    with _roots.heap.statement_context:
                                        value_162 = local_t2p_l125_dfc203f750_146
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = _Cell("many")
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = "элементаў"
                                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_163, value_164, value_167)
                                    value_169 = local_t2p_l125_dfc203f750_146
                                    value_170 = value_169
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_144, value_145, value_171)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l124_90f030d837_141
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell("verb")
                                _stmt_stack[-1].append(value_175)
                                value_176 = "мець"
                                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_174, value_175, value_178)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_180 = local_t2p_l124_90f030d837_141
                            value_181 = value_180
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_139, value_140, value_182)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_184 = local_t2p_l119_ee62bc8e3f_44
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell("map")
                        _stmt_stack[-1].append(value_186)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_187 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_187)
                                local_t2p_l126_a538c967b7_187 = value_187
                                _roots.scopes[-1].append(local_t2p_l126_a538c967b7_187)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_189 = local_t2p_l126_a538c967b7_187
                                value_190 = _Cell(value_189)
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell("unit")
                                _stmt_stack[-1].append(value_191)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_192 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_192)
                                        local_t2p_l127_ca7e0756c7_192 = value_192
                                        _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_192)
                                    with _roots.heap.statement_context:
                                        value_194 = local_t2p_l127_ca7e0756c7_192
                                        value_195 = _Cell(value_194)
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _Cell("one")
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = "элемент"
                                        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = _Cell(value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_195, value_196, value_199)
                                    with _roots.heap.statement_context:
                                        value_201 = local_t2p_l127_ca7e0756c7_192
                                        value_202 = _Cell(value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = _Cell("few")
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = "элементы"
                                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = _Cell(value_205)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_202, value_203, value_206)
                                    with _roots.heap.statement_context:
                                        value_208 = local_t2p_l127_ca7e0756c7_192
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = _Cell("many")
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = "элементаў"
                                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_209, value_210, value_213)
                                    value_215 = local_t2p_l127_ca7e0756c7_192
                                    value_216 = value_215
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_190, value_191, value_217)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_219 = local_t2p_l126_a538c967b7_187
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = _Cell("verb")
                                _stmt_stack[-1].append(value_221)
                                value_222 = "мець"
                                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                                _stmt_stack[-1].append(value_223)
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_220, value_221, value_224)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_226 = local_t2p_l126_a538c967b7_187
                            value_227 = value_226
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_185, value_186, value_228)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_230 = local_t2p_l119_ee62bc8e3f_44
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell("file")
                        _stmt_stack[-1].append(value_232)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_233 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_233)
                                local_t2p_l128_3a025aedb1_233 = value_233
                                _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_233)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_235 = local_t2p_l128_3a025aedb1_233
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = _Cell("unit")
                                _stmt_stack[-1].append(value_237)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_238 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_238)
                                        local_t2p_l129_56603719a4_238 = value_238
                                        _roots.scopes[-1].append(local_t2p_l129_56603719a4_238)
                                    with _roots.heap.statement_context:
                                        value_240 = local_t2p_l129_56603719a4_238
                                        value_241 = _Cell(value_240)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = _Cell("one")
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = "байт"
                                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = _Cell(value_244)
                                        _stmt_stack[-1].append(value_245)
                                        value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_241, value_242, value_245)
                                    with _roots.heap.statement_context:
                                        value_247 = local_t2p_l129_56603719a4_238
                                        value_248 = _Cell(value_247)
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = _Cell("few")
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = "байты"
                                        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                        _stmt_stack[-1].append(value_251)
                                        value_252 = _Cell(value_251)
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_248, value_249, value_252)
                                    with _roots.heap.statement_context:
                                        value_254 = local_t2p_l129_56603719a4_238
                                        value_255 = _Cell(value_254)
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = _Cell("many")
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = "байтаў"
                                        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = _Cell(value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_255, value_256, value_259)
                                    value_261 = local_t2p_l129_56603719a4_238
                                    value_262 = value_261
                                value_263 = _Cell(value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_236, value_237, value_263)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_265 = local_t2p_l128_3a025aedb1_233
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell("verb")
                                _stmt_stack[-1].append(value_267)
                                value_268 = "мець"
                                value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_266, value_267, value_270)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_272 = local_t2p_l128_3a025aedb1_233
                            value_273 = value_272
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_231, value_232, value_274)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_276 = local_t2p_l119_ee62bc8e3f_44
                    value_277 = value_276
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_278)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_280 = local_t2p_l117_eddef7ff3e_19
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_282 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_282)
                        local_t2p_l130_57da4bd172_282 = value_282
                        _roots.scopes[-1].append(local_t2p_l130_57da4bd172_282)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_284 = local_t2p_l130_57da4bd172_282
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell("regex")
                        _stmt_stack[-1].append(value_286)
                        value_287 = "увод"
                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_285, value_286, value_289)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_291 = local_t2p_l130_57da4bd172_282
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell("email")
                        _stmt_stack[-1].append(value_293)
                        value_294 = "email адрас"
                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_292, value_293, value_296)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_298 = local_t2p_l130_57da4bd172_282
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell("url")
                        _stmt_stack[-1].append(value_300)
                        value_301 = "URL"
                        value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_301,))
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_299, value_300, value_303)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_305 = local_t2p_l130_57da4bd172_282
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell("emoji")
                        _stmt_stack[-1].append(value_307)
                        value_308 = "эмодзі"
                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_306, value_307, value_310)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_312 = local_t2p_l130_57da4bd172_282
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell("uuid")
                        _stmt_stack[-1].append(value_314)
                        value_315 = "UUID"
                        value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_315,))
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_313, value_314, value_317)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_319 = local_t2p_l130_57da4bd172_282
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell("uuidv4")
                        _stmt_stack[-1].append(value_321)
                        value_322 = "UUIDv4"
                        value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_322,))
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_320, value_321, value_324)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_326 = local_t2p_l130_57da4bd172_282
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell("uuidv6")
                        _stmt_stack[-1].append(value_328)
                        value_329 = "UUIDv6"
                        value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_329,))
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_327, value_328, value_331)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_333 = local_t2p_l130_57da4bd172_282
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell("nanoid")
                        _stmt_stack[-1].append(value_335)
                        value_336 = "nanoid"
                        value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_336,))
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_334, value_335, value_338)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_340 = local_t2p_l130_57da4bd172_282
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell("guid")
                        _stmt_stack[-1].append(value_342)
                        value_343 = "GUID"
                        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_343,))
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_341, value_342, value_345)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_347 = local_t2p_l130_57da4bd172_282
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell("cuid")
                        _stmt_stack[-1].append(value_349)
                        value_350 = "cuid"
                        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_350,))
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_348, value_349, value_352)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_354 = local_t2p_l130_57da4bd172_282
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell("cuid2")
                        _stmt_stack[-1].append(value_356)
                        value_357 = "cuid2"
                        value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_357,))
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell(value_358)
                        _stmt_stack[-1].append(value_359)
                        value_360 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_355, value_356, value_359)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_361 = local_t2p_l130_57da4bd172_282
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell("ulid")
                        _stmt_stack[-1].append(value_363)
                        value_364 = "ULID"
                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_364,))
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_362, value_363, value_366)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_368 = local_t2p_l130_57da4bd172_282
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell("xid")
                        _stmt_stack[-1].append(value_370)
                        value_371 = "XID"
                        value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_369, value_370, value_373)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_375 = local_t2p_l130_57da4bd172_282
                        value_376 = _Cell(value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell("ksuid")
                        _stmt_stack[-1].append(value_377)
                        value_378 = "KSUID"
                        value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_378,))
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_376, value_377, value_380)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_382 = local_t2p_l130_57da4bd172_282
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = _Cell("datetime")
                        _stmt_stack[-1].append(value_384)
                        value_385 = "ISO дата і час"
                        value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_385,))
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_383, value_384, value_387)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_389 = local_t2p_l130_57da4bd172_282
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell("date")
                        _stmt_stack[-1].append(value_391)
                        value_392 = "ISO дата"
                        value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_392,))
                        _stmt_stack[-1].append(value_393)
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_390, value_391, value_394)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_396 = local_t2p_l130_57da4bd172_282
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = _Cell("time")
                        _stmt_stack[-1].append(value_398)
                        value_399 = "ISO час"
                        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_399,))
                        _stmt_stack[-1].append(value_400)
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_397, value_398, value_401)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_403 = local_t2p_l130_57da4bd172_282
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell("duration")
                        _stmt_stack[-1].append(value_405)
                        value_406 = "ISO працягласць"
                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_406,))
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_404, value_405, value_408)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_410 = local_t2p_l130_57da4bd172_282
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = _Cell("ipv4")
                        _stmt_stack[-1].append(value_412)
                        value_413 = "IPv4 адрас"
                        value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                        _stmt_stack[-1].append(value_414)
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_411, value_412, value_415)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_417 = local_t2p_l130_57da4bd172_282
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = _Cell("ipv6")
                        _stmt_stack[-1].append(value_419)
                        value_420 = "IPv6 адрас"
                        value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_420,))
                        _stmt_stack[-1].append(value_421)
                        value_422 = _Cell(value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_418, value_419, value_422)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_424 = local_t2p_l130_57da4bd172_282
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = _Cell("mac")
                        _stmt_stack[-1].append(value_426)
                        value_427 = "MAC адрас"
                        value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell(value_428)
                        _stmt_stack[-1].append(value_429)
                        value_430 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_425, value_426, value_429)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_431 = local_t2p_l130_57da4bd172_282
                        value_432 = _Cell(value_431)
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell("cidrv4")
                        _stmt_stack[-1].append(value_433)
                        value_434 = "IPv4 дыяпазон"
                        value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_434,))
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_432, value_433, value_436)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_438 = local_t2p_l130_57da4bd172_282
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell("cidrv6")
                        _stmt_stack[-1].append(value_440)
                        value_441 = "IPv6 дыяпазон"
                        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                        _stmt_stack[-1].append(value_442)
                        value_443 = _Cell(value_442)
                        _stmt_stack[-1].append(value_443)
                        value_444 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_439, value_440, value_443)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_445 = local_t2p_l130_57da4bd172_282
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        value_447 = _Cell("base64")
                        _stmt_stack[-1].append(value_447)
                        value_448 = "радок у фармаце base64"
                        value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_448,))
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_446, value_447, value_450)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_452 = local_t2p_l130_57da4bd172_282
                        value_453 = _Cell(value_452)
                        _stmt_stack[-1].append(value_453)
                        value_454 = _Cell("base64url")
                        _stmt_stack[-1].append(value_454)
                        value_455 = "радок у фармаце base64url"
                        value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_455,))
                        _stmt_stack[-1].append(value_456)
                        value_457 = _Cell(value_456)
                        _stmt_stack[-1].append(value_457)
                        value_458 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_453, value_454, value_457)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_459 = local_t2p_l130_57da4bd172_282
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = _Cell("json_string")
                        _stmt_stack[-1].append(value_461)
                        value_462 = "JSON радок"
                        value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_462,))
                        _stmt_stack[-1].append(value_463)
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_460, value_461, value_464)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_466 = local_t2p_l130_57da4bd172_282
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = _Cell("e164")
                        _stmt_stack[-1].append(value_468)
                        value_469 = "нумар E.164"
                        value_470 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_469,))
                        _stmt_stack[-1].append(value_470)
                        value_471 = _Cell(value_470)
                        _stmt_stack[-1].append(value_471)
                        value_472 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_467, value_468, value_471)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_473 = local_t2p_l130_57da4bd172_282
                        value_474 = _Cell(value_473)
                        _stmt_stack[-1].append(value_474)
                        value_475 = _Cell("credit_card")
                        _stmt_stack[-1].append(value_475)
                        value_476 = "нумар крэдытнай карты"
                        value_477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_476,))
                        _stmt_stack[-1].append(value_477)
                        value_478 = _Cell(value_477)
                        _stmt_stack[-1].append(value_478)
                        value_479 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_474, value_475, value_478)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_480 = local_t2p_l130_57da4bd172_282
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        value_482 = _Cell("currency_code")
                        _stmt_stack[-1].append(value_482)
                        value_483 = "код валюты"
                        value_484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_483,))
                        _stmt_stack[-1].append(value_484)
                        value_485 = _Cell(value_484)
                        _stmt_stack[-1].append(value_485)
                        value_486 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_481, value_482, value_485)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_487 = local_t2p_l130_57da4bd172_282
                        value_488 = _Cell(value_487)
                        _stmt_stack[-1].append(value_488)
                        value_489 = _Cell("iban")
                        _stmt_stack[-1].append(value_489)
                        value_490 = "IBAN"
                        value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_490,))
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell(value_491)
                        _stmt_stack[-1].append(value_492)
                        value_493 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_488, value_489, value_492)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_494 = local_t2p_l130_57da4bd172_282
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = _Cell("jwt")
                        _stmt_stack[-1].append(value_496)
                        value_497 = "JWT"
                        value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_497,))
                        _stmt_stack[-1].append(value_498)
                        value_499 = _Cell(value_498)
                        _stmt_stack[-1].append(value_499)
                        value_500 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_495, value_496, value_499)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_501 = local_t2p_l130_57da4bd172_282
                        value_502 = _Cell(value_501)
                        _stmt_stack[-1].append(value_502)
                        value_503 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_503)
                        value_504 = "увод"
                        value_505 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_504,))
                        _stmt_stack[-1].append(value_505)
                        value_506 = _Cell(value_505)
                        _stmt_stack[-1].append(value_506)
                        value_507 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_502, value_503, value_506)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_508 = local_t2p_l130_57da4bd172_282
                    value_509 = value_508
                value_510 = _Cell(value_509)
                _stmt_stack[-1].append(value_510)
                value_511 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_281, value_510)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_512 = local_t2p_l118_0f6ac37989_23
                value_513 = _Cell(value_512)
                _stmt_stack[-1].append(value_513)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_514 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_514)
                        local_t2p_l131_8161343142_514 = value_514
                        _roots.scopes[-1].append(local_t2p_l131_8161343142_514)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_516 = local_t2p_l131_8161343142_514
                        value_517 = _Cell(value_516)
                        _stmt_stack[-1].append(value_517)
                        value_518 = _Cell("nan")
                        _stmt_stack[-1].append(value_518)
                        value_519 = "NaN"
                        value_520 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_519,))
                        _stmt_stack[-1].append(value_520)
                        value_521 = _Cell(value_520)
                        _stmt_stack[-1].append(value_521)
                        value_522 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_517, value_518, value_521)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_523 = local_t2p_l131_8161343142_514
                        value_524 = _Cell(value_523)
                        _stmt_stack[-1].append(value_524)
                        value_525 = _Cell("number")
                        _stmt_stack[-1].append(value_525)
                        value_526 = "лік"
                        value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_526,))
                        _stmt_stack[-1].append(value_527)
                        value_528 = _Cell(value_527)
                        _stmt_stack[-1].append(value_528)
                        value_529 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_524, value_525, value_528)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_530 = local_t2p_l131_8161343142_514
                        value_531 = _Cell(value_530)
                        _stmt_stack[-1].append(value_531)
                        value_532 = _Cell("array")
                        _stmt_stack[-1].append(value_532)
                        value_533 = "масіў"
                        value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_533,))
                        _stmt_stack[-1].append(value_534)
                        value_535 = _Cell(value_534)
                        _stmt_stack[-1].append(value_535)
                        value_536 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_531, value_532, value_535)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_537 = local_t2p_l131_8161343142_514
                    value_538 = value_537
                value_539 = _Cell(value_538)
                _stmt_stack[-1].append(value_539)
                value_540 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_513, value_539)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_541 = _Cell("")
                _stmt_stack[-1].append(value_541)
                value_542 = _Cell(1.0)
                _stmt_stack[-1].append(value_542)
                value_543 = _Cell("(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Няправільны ўвод: чакаўся instanceof ${issue.expected}, атрымана ${received}`;\n                }\n                return `Няправільны ўвод: чакаўся ${expected}, атрымана ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Няправільны ўвод: чакалася ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Няправільны варыянт: чакаўся адзін з ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    const maxValue = Number(issue.maximum);\n                    const unit = getBelarusianPlural(maxValue, sizing.unit.one, sizing.unit.few, sizing.unit.many);\n                    return `Занадта вялікі: чакалася, што ${issue.origin ?? \"значэнне\"} павінна ${sizing.verb} ${adj}${issue.maximum.toString()} ${unit}`;\n                }\n                return `Занадта вялікі: чакалася, што ${issue.origin ?? \"значэнне\"} павінна быць ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    const minValue = Number(issue.minimum);\n                    const unit = getBelarusianPlural(minValue, sizing.unit.one, sizing.unit.few, sizing.unit.many);\n                    return `Занадта малы: чакалася, што ${issue.origin} павінна ${sizing.verb} ${adj}${issue.minimum.toString()} ${unit}`;\n                }\n                return `Занадта малы: чакалася, што ${issue.origin} павінна быць ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Няправільны радок: павінен пачынацца з \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Няправільны радок: павінен заканчвацца на \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Няправільны радок: павінен змяшчаць \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Няправільны радок: павінен адпавядаць шаблону ${_issue.pattern}`;\n                return `Няправільны ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Няправільны лік: павінен быць кратным ${issue.divisor}`;\n            case \"unrecognized_keys\":\n                return `Нераспазнаны ${issue.keys.length > 1 ? \"ключы\" : \"ключ\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Няправільны ключ у ${issue.origin}`;\n            case \"invalid_union\":\n                return \"Няправільны ўвод\";\n            case \"invalid_element\":\n                return `Няправільнае значэнне ў ${issue.origin}`;\n            default:\n                return `Няправільны ўвод`;\n        }\n    }")
                _stmt_stack[-1].append(value_543)
                value_544 = _Cell(False)
                _stmt_stack[-1].append(value_544)
                value_545 = _Cell(True)
                _stmt_stack[-1].append(value_545)
                value_546 = local_t2p_l115_7d3eede67d_6
                value_547 = _Cell(value_546)
                _stmt_stack[-1].append(value_547)
                value_548 = local_t2p_l117_eddef7ff3e_19
                value_549 = _Cell(value_548)
                _stmt_stack[-1].append(value_549)
                value_550 = local_t2p_l118_0f6ac37989_23
                value_551 = _Cell(value_550)
                _stmt_stack[-1].append(value_551)
                def value_552(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_bd6bc1ba10(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_553 = capture0.get()
                        value_554 = _Cell(value_553)
                        value_555 = capture1.get()
                        value_556 = _Cell(value_555)
                        value_557 = capture2.get()
                        value_558 = _Cell(value_557)
                        return value_552(value_554, value_556, value_558)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_bd6bc1ba10, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_bd6bc1ba10), (state, capture0, capture1, capture2,))
                value_559 = _roots.keep(value_552(value_547, value_549, value_551))
                value_560 = _Cell(value_559)
                _stmt_stack[-1].append(value_560)
                value_561 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_541, value_542, value_543, value_544, value_545, value_560)
                _stmt_stack[-1].append(value_561)
                _roots.operands[0].append(value_561)
                return value_561
            except (_Return, _Thrown) as _stmt_error:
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
                value_562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_562)
                return value_562
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_c8e36f6ad9(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8e36f6ad9"
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l135_096085a258_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l133_93c8fd8dd5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn____npm_cache_packages_e149b34141797f1bdf_11ecd07123(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ea1de2ea12 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ea1de2ea12(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ea1de2ea12"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea1de2ea12, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea1de2ea12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea1de2ea12 = True
    with state._heap.frame(state, (local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l140_e536a2cffc_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l140_e536a2cffc_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("localeError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_113e5153c3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("error")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l141_870182163f_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l141_870182163f_17)
                            value_20 = value_19
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("error")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_21, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_8, value_9, value_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l140_e536a2cffc_5
                    value_28 = value_27
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_5c90a40363(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c90a40363"
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l145_0cd52f4c23_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l142_7614050236_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l143_6d81c35155_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l144_afba9a0f90_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_e149b34141797f1bdf_ea1de2ea12(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_e149b34141797f1bdf_25f3a43af4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_25f3a43af4"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_812d98b4f0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_a90e8d0872(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a90e8d0872"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_dfd00ac4aa.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f5d57a78cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_f5d57a78cb(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f5d57a78cb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5d57a78cb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5d57a78cb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5d57a78cb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_812d98b4f0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_8c19e7ad70(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8c19e7ad70, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8c19e7ad70), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_82e053da64(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_82e053da64, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_82e053da64), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_812d98b4f0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_0320a502f7(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_0320a502f7, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_0320a502f7), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_1e109bdd07(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1e109bdd07, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1e109bdd07), (state, ))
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_216c445103 = False
def fn____npm_cache_packages_e149b34141797f1bdf_216c445103(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_216c445103"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_216c445103, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_216c445103:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_216c445103 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("error")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e3831566e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e3831566e1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e3831566e1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3831566e1, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3831566e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3831566e1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("default")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function () {\n    return {\n        localeError: error(),\n    };\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_5c90a40363(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5c90a40363, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5c90a40363), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, value_1, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb9788bfd6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb9788bfd6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb9788bfd6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb9788bfd6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb9788bfd6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb9788bfd6 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_e6749d2926(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e6749d2926"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_f5d57a78cb(state)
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
