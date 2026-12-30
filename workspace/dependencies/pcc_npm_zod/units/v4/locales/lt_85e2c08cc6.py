# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_4b48f3d6ec(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f6c745f6a73_s7432705f7377697463685f627265616b5f34343039"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_4b48f3d6ec._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_4b48f3d6ec(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e71dd8e6f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e71dd8e6f5(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e71dd8e6f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e71dd8e6f5, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e71dd8e6f5:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e71dd8e6f5 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("abs")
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
                value_9 = _Cell("last")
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
                value_13 = _Cell("last2")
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
                value_17 = local_t2p_l5_b0cb50bf84_7
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Math")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(True)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l8_73d7c64049_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l8_73d7c64049_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l8_73d7c64049_21
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = "abs"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l9_48b1474cb7_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l8_73d7c64049_21
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l9_48b1474cb7_28
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_31, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l10_bfb1783f2d_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l10_bfb1783f2d_34
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l8_73d7c64049_21
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l9_48b1474cb7_28
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    with _roots.heap.scope_context:
                        try:
                            value_42 = local_t2p_l4_683efe3e44_3.get()
                            value_43 = _Cell(value_42)
                            value_44 = _Vector([value_43], 1)
                            local_t2p_l11_3de17e38ad_44 = _roots.bind(_Cell(value_44))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l11_3de17e38ad_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_37, value_39, value_41, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l6_67104717c4_11
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l5_b0cb50bf84_7
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = 10.0
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185(state, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l7_cf2c831fd4_15
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l5_b0cb50bf84_7
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = 100.0
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_71,))
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185(state, value_70, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l7_cf2c831fd4_15
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = 11.0
                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_81,))
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell("Ge")
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_80, value_83, value_84)
                                value_86 = value_85
                                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                                _stmt_stack[-1].append(value_87)
                                local_t2p_l12_ce5cecb714_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_87)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_89 = local_t2p_l12_ce5cecb714_87
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_90)
                            if value_91:
                                value_93 = local_t2p_l7_cf2c831fd4_15
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = 19.0
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_97,))
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell("Le")
                                _stmt_stack[-1].append(value_100)
                                value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_96, value_99, value_100)
                                value_102 = value_101
                                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                                _stmt_stack[-1].append(value_103)
                                value_92 = value_103
                            else:
                                value_104 = local_t2p_l12_ce5cecb714_87
                                value_92 = value_104
                            value_105 = _roots.keep(value_92)
                        local_t2p_l13_7c5e0b83ce_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_107 = local_t2p_l13_7c5e0b83ce_105
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_108)
                    if value_109:
                        value_111 = local_t2p_l13_7c5e0b83ce_105
                        value_110 = value_111
                    else:
                        value_112 = local_t2p_l6_67104717c4_11
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = 0.0
                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_116,))
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_115, value_118)
                        value_120 = value_119
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_120,))
                        _stmt_stack[-1].append(value_121)
                        value_110 = value_121
                    value_122 = _roots.keep(value_110)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_123)
                if value_124:
                    try:
                        value_125 = "many"
                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                        _roots.operands[0].append(value_126)
                        return value_126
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
                value_127 = local_t2p_l6_67104717c4_11
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = 1.0
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_131,))
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_130, value_133)
                value_135 = value_134
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                if value_138:
                    try:
                        value_139 = "one"
                        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                        _roots.operands[0].append(value_140)
                        return value_140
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
                value_141 = "few"
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                _roots.operands[0].append(value_142)
                return value_142
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_143)
                return value_143
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_746c9cb843 = False
def fn____npm_cache_packages_e149b34141797f1bdf_746c9cb843(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_746c9cb843"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_746c9cb843, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_746c9cb843:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_746c9cb843 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_80ceb27e2d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("capitalizeFirstCharacter")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(1.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("(text) => {\n    return text.charAt(0).toUpperCase() + text.slice(1);\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_1f5b656ddf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1f5b656ddf, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1f5b656ddf), (state, ))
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
            _stmt_stack.append([])
            try:
                value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_6972ad08bc.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("error")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("() => {\n    const Sizable = {\n        string: {\n            unit: {\n                one: \"simbolis\",\n                few: \"simboliai\",\n                many: \"simbolių\",\n            },\n            verb: {\n                smaller: {\n                    inclusive: \"turi būti ne ilgesnė kaip\",\n                    notInclusive: \"turi būti trumpesnė kaip\",\n                },\n                bigger: {\n                    inclusive: \"turi būti ne trumpesnė kaip\",\n                    notInclusive: \"turi būti ilgesnė kaip\",\n                },\n            },\n        },\n        file: {\n            unit: {\n                one: \"baitas\",\n                few: \"baitai\",\n                many: \"baitų\",\n            },\n            verb: {\n                smaller: {\n                    inclusive: \"turi būti ne didesnis kaip\",\n                    notInclusive: \"turi būti mažesnis kaip\",\n                },\n                bigger: {\n                    inclusive: \"turi būti ne mažesnis kaip\",\n                    notInclusive: \"turi būti didesnis kaip\",\n                },\n            },\n        },\n        array: {\n            unit: {\n                one: \"elementą\",\n                few: \"elementus\",\n                many: \"elementų\",\n            },\n            verb: {\n                smaller: {\n                    inclusive: \"turi turėti ne daugiau kaip\",\n                    notInclusive: \"turi turėti mažiau kaip\",\n                },\n                bigger: {\n                    inclusive: \"turi turėti ne mažiau kaip\",\n                    notInclusive: \"turi turėti daugiau kaip\",\n                },\n            },\n        },\n        set: {\n            unit: {\n                one: \"elementą\",\n                few: \"elementus\",\n                many: \"elementų\",\n            },\n            verb: {\n                smaller: {\n                    inclusive: \"turi turėti ne daugiau kaip\",\n                    notInclusive: \"turi turėti mažiau kaip\",\n                },\n                bigger: {\n                    inclusive: \"turi turėti ne mažiau kaip\",\n                    notInclusive: \"turi turėti daugiau kaip\",\n                },\n            },\n        },\n    };\n    function getSizing(origin, unitType, inclusive, targetShouldBe) {\n        const result = Sizable[origin] ?? null;\n        if (result === null)\n            return result;\n        return {\n            unit: result.unit[unitType],\n            verb: result.verb[targetShouldBe][inclusive ? \"inclusive\" : \"notInclusive\"],\n        };\n    }\n    const FormatDictionary = {\n        regex: \"įvestis\",\n        email: \"el. pašto adresas\",\n        url: \"URL\",\n        emoji: \"jaustukas\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"ISO data ir laikas\",\n        date: \"ISO data\",\n        time: \"ISO laikas\",\n        duration: \"ISO trukmė\",\n        ipv4: \"IPv4 adresas\",\n        ipv6: \"IPv6 adresas\",\n        mac: \"MAC adresas\",\n        cidrv4: \"IPv4 tinklo prefiksas (CIDR)\",\n        cidrv6: \"IPv6 tinklo prefiksas (CIDR)\",\n        base64: \"base64 užkoduota eilutė\",\n        base64url: \"base64url užkoduota eilutė\",\n        json_string: \"JSON eilutė\",\n        e164: \"E.164 numeris\",\n        credit_card: \"kredito kortelės numeris\",\n        currency_code: \"valiutos kodas\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"įvestis\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n        number: \"skaičius\",\n        bigint: \"sveikasis skaičius\",\n        string: \"eilutė\",\n        boolean: \"loginė reikšmė\",\n        undefined: \"neapibrėžta reikšmė\",\n        function: \"funkcija\",\n        symbol: \"simbolis\",\n        array: \"masyvas\",\n        object: \"objektas\",\n        null: \"nulinė reikšmė\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Gautas tipas ${received}, o tikėtasi - instanceof ${issue.expected}`;\n                }\n                return `Gautas tipas ${received}, o tikėtasi - ${expected}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Privalo būti ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Privalo būti vienas iš ${util.joinValues(issue.values, \"|\")} pasirinkimų`;\n            case \"too_big\": {\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                const sizing = getSizing(issue.origin, getUnitTypeFromNumber(Number(issue.maximum)), issue.inclusive ?? false, \"smaller\");\n                if (sizing?.verb)\n                    return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} ${sizing.verb} ${issue.maximum.toString()} ${sizing.unit ?? \"elementų\"}`;\n                const adj = issue.inclusive ? \"ne didesnis kaip\" : \"mažesnis kaip\";\n                return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} turi būti ${adj} ${issue.maximum.toString()} ${sizing?.unit}`;\n            }\n            case \"too_small\": {\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                const sizing = getSizing(issue.origin, getUnitTypeFromNumber(Number(issue.minimum)), issue.inclusive ?? false, \"bigger\");\n                if (sizing?.verb)\n                    return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} ${sizing.verb} ${issue.minimum.toString()} ${sizing.unit ?? \"elementų\"}`;\n                const adj = issue.inclusive ? \"ne mažesnis kaip\" : \"didesnis kaip\";\n                return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} turi būti ${adj} ${issue.minimum.toString()} ${sizing?.unit}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `Eilutė privalo prasidėti \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `Eilutė privalo pasibaigti \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Eilutė privalo įtraukti \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Eilutė privalo atitikti ${_issue.pattern}`;\n                return `Neteisingas ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Skaičius privalo būti ${issue.divisor} kartotinis.`;\n            case \"unrecognized_keys\":\n                return `Neatpažint${issue.keys.length > 1 ? \"i\" : \"as\"} rakt${issue.keys.length > 1 ? \"ai\" : \"as\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return \"Rastas klaidingas raktas\";\n            case \"invalid_union\":\n                return \"Klaidinga įvestis\";\n            case \"invalid_element\": {\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} turi klaidingą įvestį`;\n            }\n            default:\n                return \"Klaidinga įvestis\";\n        }\n    };\n}")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_10ad8130a2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_21()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_10ad8130a2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_10ad8130a2), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_16, value_17, value_18, value_19, value_20, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_245775f6b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_245775f6b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_245775f6b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_245775f6b9, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_245775f6b9:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_245775f6b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l14_1e0578a88a_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l14_1e0578a88a_3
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2baea60c45 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2baea60c45(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2baea60c45"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baea60c45, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baea60c45:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2baea60c45 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e1a7825d2d.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_e1a7825d2d.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_e1a7825d2d.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_856f212647 = False
def fn____npm_cache_packages_e149b34141797f1bdf_856f212647(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_856f212647"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_856f212647, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_856f212647:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_856f212647 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_e1a7825d2d.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_de94b02d20(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_de94b02d20, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_de94b02d20), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l15_c11a0aeb31_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l15_c11a0aeb31_10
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

def fn____npm_cache_packages_e149b34141797f1bdf_d34cc6580d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d34cc6580d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l16_0ee134e0ea_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l16_0ee134e0ea_1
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e47bd1813 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e47bd1813(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e47bd1813"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e47bd1813, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e47bd1813:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e47bd1813 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dfdcc3b75a = False
def fn____npm_cache_packages_e149b34141797f1bdf_dfdcc3b75a(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dfdcc3b75a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dfdcc3b75a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dfdcc3b75a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dfdcc3b75a = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_5 = local_t2p_l20_414de710bd_3.get()
                                local_t2p_l21_5df930dc86_5 = value_5
                                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_5)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l21_5df930dc86_5
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = "charAt"
                                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                                _stmt_stack[-1].append(value_12)
                                local_t2p_l22_ac72df1520_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_12)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l21_5df930dc86_5
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l22_ac72df1520_12
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l23_70c7383ef8_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_18)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = local_t2p_l23_70c7383ef8_18
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l21_5df930dc86_5
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l22_ac72df1520_12
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            with _roots.heap.scope_context:
                                try:
                                    value_26 = 0.0
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                                    value_28 = _Cell(value_27)
                                    value_29 = _Vector([value_28], 1)
                                    local_t2p_l24_80c640f929_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = _roots.keep(local_t2p_l24_80c640f929_29)
                                value_32 = value_31
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = value_34
                        local_t2p_l25_e68f9c066f_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l25_e68f9c066f_35
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = "toUpperCase"
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l26_3953cfda15_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l25_e68f9c066f_35
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l26_3953cfda15_42
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l27_bbe1d21ecf_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l27_bbe1d21ecf_48
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l25_e68f9c066f_35
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l26_3953cfda15_42
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    with _roots.heap.scope_context:
                        try:
                            value_56 = _Vector([], 0)
                            local_t2p_l28_fa5f01525c_56 = _roots.bind(_Cell(value_56))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l28_fa5f01525c_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                with _roots.heap.scope_context:
                    try:
                        value_64 = local_t2p_l20_414de710bd_3.get()
                        local_t2p_l29_4c5d1997b2_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_64)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l29_4c5d1997b2_64
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = "slice"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_67, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l30_f4b3324412_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l30_f4b3324412_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l29_4c5d1997b2_64
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l30_f4b3324412_71
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_74, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l31_c45a39a612_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l31_c45a39a612_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = local_t2p_l31_c45a39a612_77
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l29_4c5d1997b2_64
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = local_t2p_l30_f4b3324412_71
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    with _roots.heap.scope_context:
                        try:
                            value_85 = 1.0
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_85,))
                            value_87 = _Cell(value_86)
                            value_88 = _Vector([value_87], 1)
                            local_t2p_l32_adacdc6612_88 = _roots.bind(_Cell(value_88))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_90 = _roots.keep(local_t2p_l32_adacdc6612_88)
                        value_91 = value_90
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_80, value_82, value_84, value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = value_93
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_63, value_95)
                _stmt_stack[-1].append(value_96)
                _roots.operands[0].append(value_96)
                return value_96
            except (_Return, _Thrown) as _stmt_error:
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
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_97)
                return value_97
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1f5b656ddf = False
def fn____npm_cache_packages_e149b34141797f1bdf_1f5b656ddf(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f5b656ddf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f5b656ddf, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f5b656ddf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f5b656ddf = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_dfdcc3b75a(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b87aea873 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b87aea873(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, local_t2p_l40_8779ef86a9_3, local_t2p_l41_2e65edf862_4, local_t2p_l42_cf6373f4d7_5, local_t2p_l43_afdf41e8b9_6, local_t2p_l44_98e87f3811_7, local_t2p_l45_43479e4ff3_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b87aea873"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b87aea873, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b87aea873:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b87aea873 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, local_t2p_l40_8779ef86a9_3, local_t2p_l41_2e65edf862_4, local_t2p_l42_cf6373f4d7_5, local_t2p_l43_afdf41e8b9_6, local_t2p_l44_98e87f3811_7, local_t2p_l45_43479e4ff3_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("result")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l46_1d7e83e9bb_12 = value_12
                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l46_1d7e83e9bb_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l37_91a9f6584d_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l42_cf6373f4d7_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l47_e24738c294_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l47_e24738c294_22
                    value_25 = value_24.tag
                    value_26 = value_25 == 0
                    value_27 = value_26
                    if not value_26:
                        value_28 = local_t2p_l47_e24738c294_22
                        value_29 = value_28.tag
                        value_30 = value_29 == 1
                        value_27 = value_30
                    if value_27:
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_32)
                        value_31 = value_32
                    else:
                        value_33 = local_t2p_l47_e24738c294_22
                        value_31 = value_33
                    value_34 = _roots.keep(value_31)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l46_1d7e83e9bb_12
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_40, value_42)
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l46_1d7e83e9bb_12
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_51 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l48_6e13c3f6c3_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l48_6e13c3f6c3_51
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("unit")
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l46_1d7e83e9bb_12
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("unit")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l43_afdf41e8b9_6.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_62, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_54, value_55, value_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l48_6e13c3f6c3_51
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("verb")
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l46_1d7e83e9bb_12
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("verb")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l45_43479e4ff3_8.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_77, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l44_98e87f3811_7.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_83)
                        if value_84:
                            value_86 = "inclusive"
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                            _stmt_stack[-1].append(value_87)
                            value_85 = value_87
                        else:
                            value_88 = "notInclusive"
                            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                            _stmt_stack[-1].append(value_89)
                            value_85 = value_89
                        value_90 = _Cell(value_85)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_81, value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_69, value_70, value_92)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = local_t2p_l48_6e13c3f6c3_51
                    value_95 = value_94
                _roots.operands[0].append(value_95)
                return value_95
            except (_Return, _Thrown) as _stmt_error:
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
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_96)
                return value_96
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d6e8629d71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d6e8629d71(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l52_4223434bf1_3, local_t2p_l53_5fc9cb59f5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d6e8629d71"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6e8629d71, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6e8629d71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6e8629d71 = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l52_4223434bf1_3, local_t2p_l53_5fc9cb59f5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l49_dfa465f779_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l53_5fc9cb59f5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l50_a93244f920_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l51_495981ac44_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l52_4223434bf1_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l53_5fc9cb59f5_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l53_5fc9cb59f5_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l53_5fc9cb59f5_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l53_5fc9cb59f5_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(3.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = fn____npm_cache_packages_e149b34141797f1bdf_7b87aea873(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25, value_30, value_35)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, local_t2p_l57_b6d032597d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102 = True
    with state._heap.frame(state, (local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, local_t2p_l57_b6d032597d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l55_88de113ff7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l57_b6d032597d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l54_0591951947_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l57_b6d032597d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_e71dd8e6f5(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_77b3b049a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_77b3b049a6(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3, local_t2p_l62_b3013a9588_4, local_t2p_l63_db453540ac_5, local_t2p_l64_adcd6ff785_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_77b3b049a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_77b3b049a6, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_77b3b049a6:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_77b3b049a6 = True
    with state._heap.frame(state, (local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3, local_t2p_l62_b3013a9588_4, local_t2p_l63_db453540ac_5, local_t2p_l64_adcd6ff785_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l64_adcd6ff785_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("code")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l65_f9c133897b_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l66_5e235f308e_12 = 11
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
                                    value_16 = local_t2p_l66_5e235f308e_12
                                    value_17 = value_16 == 11
                                    value_18 = value_17
                                    if value_17:
                                        value_19 = local_t2p_l65_f9c133897b_11
                                        value_20 = "invalid_type"
                                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._equal_e18b50ad06c684(value_19, value_21)
                                        value_18 = value_22
                                    if value_18:
                                        def value_23():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 0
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
                                    value_24 = local_t2p_l66_5e235f308e_12
                                    value_25 = value_24 == 11
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l65_f9c133897b_11
                                        value_28 = "invalid_value"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._equal_e18b50ad06c684(value_27, value_29)
                                        value_26 = value_30
                                    if value_26:
                                        def value_31():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 1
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
                                    value_32 = local_t2p_l66_5e235f308e_12
                                    value_33 = value_32 == 11
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l65_f9c133897b_11
                                        value_36 = "too_big"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._equal_e18b50ad06c684(value_35, value_37)
                                        value_34 = value_38
                                    if value_34:
                                        def value_39():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 2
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
                                    value_40 = local_t2p_l66_5e235f308e_12
                                    value_41 = value_40 == 11
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l65_f9c133897b_11
                                        value_44 = "too_small"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _storage._equal_e18b50ad06c684(value_43, value_45)
                                        value_42 = value_46
                                    if value_42:
                                        def value_47():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 3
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
                                    value_48 = local_t2p_l66_5e235f308e_12
                                    value_49 = value_48 == 11
                                    value_50 = value_49
                                    if value_49:
                                        value_51 = local_t2p_l65_f9c133897b_11
                                        value_52 = "invalid_format"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._equal_e18b50ad06c684(value_51, value_53)
                                        value_50 = value_54
                                    if value_50:
                                        def value_55():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 4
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
                                    value_56 = local_t2p_l66_5e235f308e_12
                                    value_57 = value_56 == 11
                                    value_58 = value_57
                                    if value_57:
                                        value_59 = local_t2p_l65_f9c133897b_11
                                        value_60 = "not_multiple_of"
                                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._equal_e18b50ad06c684(value_59, value_61)
                                        value_58 = value_62
                                    if value_58:
                                        def value_63():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 5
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
                                    value_64 = local_t2p_l66_5e235f308e_12
                                    value_65 = value_64 == 11
                                    value_66 = value_65
                                    if value_65:
                                        value_67 = local_t2p_l65_f9c133897b_11
                                        value_68 = "unrecognized_keys"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _storage._equal_e18b50ad06c684(value_67, value_69)
                                        value_66 = value_70
                                    if value_66:
                                        def value_71():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 6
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
                                    value_72 = local_t2p_l66_5e235f308e_12
                                    value_73 = value_72 == 11
                                    value_74 = value_73
                                    if value_73:
                                        value_75 = local_t2p_l65_f9c133897b_11
                                        value_76 = "invalid_key"
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _storage._equal_e18b50ad06c684(value_75, value_77)
                                        value_74 = value_78
                                    if value_74:
                                        def value_79():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 7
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
                                    value_80 = local_t2p_l66_5e235f308e_12
                                    value_81 = value_80 == 11
                                    value_82 = value_81
                                    if value_81:
                                        value_83 = local_t2p_l65_f9c133897b_11
                                        value_84 = "invalid_union"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _storage._equal_e18b50ad06c684(value_83, value_85)
                                        value_82 = value_86
                                    if value_82:
                                        def value_87():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 8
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
                                    value_88 = local_t2p_l66_5e235f308e_12
                                    value_89 = value_88 == 11
                                    value_90 = value_89
                                    if value_89:
                                        value_91 = local_t2p_l65_f9c133897b_11
                                        value_92 = "invalid_element"
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._equal_e18b50ad06c684(value_91, value_93)
                                        value_90 = value_94
                                    if value_90:
                                        def value_95():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 9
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
                                    value_96 = local_t2p_l66_5e235f308e_12
                                    value_97 = value_96 == 11
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            try:
                                                local_t2p_l66_5e235f308e_12 = 10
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
                                    value_99 = local_t2p_l66_5e235f308e_12
                                    value_100 = value_99 <= 0
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_102 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(False)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_102, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l67_c324e1f797_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_104)
                                                    with _roots.heap.statement_context:
                                                        value_106 = _Cell("receivedType")
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(False)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_106, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l68_7c1e8a52bd_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("received")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l69_b7c6e616fa_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l67_c324e1f797_104
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_116 = local_t2p_l60_9f8a8b22eb_2.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = _Cell(value_116)
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = local_t2p_l64_adcd6ff785_6.get()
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
                                                                local_t2p_l70_df915044d4_125 = value_125
                                                                _roots.scopes[-1].append(local_t2p_l70_df915044d4_125)
                                                            value_127 = local_t2p_l70_df915044d4_125
                                                            value_128 = value_127.tag
                                                            value_129 = value_128 == 0
                                                            value_130 = value_129
                                                            if not value_129:
                                                                value_131 = local_t2p_l70_df915044d4_125
                                                                value_132 = value_131.tag
                                                                value_133 = value_132 == 1
                                                                value_130 = value_133
                                                            if value_130:
                                                                value_135 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _Cell(value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_136, value_137)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_134 = value_138
                                                            else:
                                                                value_139 = local_t2p_l70_df915044d4_125
                                                                value_134 = value_139
                                                            value_140 = _roots.keep(value_134)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_141)
                                                    with _roots.heap.statement_context:
                                                        value_143 = local_t2p_l68_7c1e8a52bd_108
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
                                                                local_t2p_l71_410ee583b3_147 = value_147
                                                                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_147)
                                                            with _roots.heap.statement_context:
                                                                value_149 = local_t2p_l71_410ee583b3_147
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = "parsedType"
                                                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell(value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_150, value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                local_t2p_l72_8a8b358134_154 = value_154
                                                                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_154)
                                                            with _roots.heap.statement_context:
                                                                value_156 = local_t2p_l71_410ee583b3_147
                                                                value_157 = _Cell(value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = local_t2p_l72_8a8b358134_154
                                                                value_159 = _Cell(value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_157, value_159)
                                                                _stmt_stack[-1].append(value_160)
                                                                local_t2p_l73_0c46b7f83c_160 = value_160
                                                                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_160)
                                                            value_162 = local_t2p_l73_0c46b7f83c_160
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = local_t2p_l71_410ee583b3_147
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = local_t2p_l72_8a8b358134_154
                                                            value_167 = _Cell(value_166)
                                                            _stmt_stack[-1].append(value_167)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_168 = local_t2p_l64_adcd6ff785_6.get()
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
                                                                    local_t2p_l74_dfd2936577_173 = _roots.bind(_Cell(value_173))
                                                                value_175 = _roots.keep(local_t2p_l74_dfd2936577_173)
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
                                                        value_182 = local_t2p_l69_b7c6e616fa_112
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_184 = local_t2p_l60_9f8a8b22eb_2.get()
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = local_t2p_l68_7c1e8a52bd_108
                                                                value_189 = _Cell(value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell(value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_187, value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                local_t2p_l75_8904cfc5f1_192 = value_192
                                                                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_192)
                                                            value_194 = local_t2p_l75_8904cfc5f1_192
                                                            value_195 = value_194.tag
                                                            value_196 = value_195 == 0
                                                            value_197 = value_196
                                                            if not value_196:
                                                                value_198 = local_t2p_l75_8904cfc5f1_192
                                                                value_199 = value_198.tag
                                                                value_200 = value_199 == 1
                                                                value_197 = value_200
                                                            if value_197:
                                                                value_202 = local_t2p_l68_7c1e8a52bd_108
                                                                value_203 = _Cell(value_202)
                                                                _stmt_stack[-1].append(value_203)
                                                                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_201 = value_204
                                                            else:
                                                                value_205 = local_t2p_l75_8904cfc5f1_192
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
                                                                local_t2p_l76_7abea40ec6_210 = value_210
                                                                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_210)
                                                            with _roots.heap.statement_context:
                                                                value_212 = local_t2p_l76_7abea40ec6_210
                                                                value_213 = _Cell(value_212)
                                                                _stmt_stack[-1].append(value_213)
                                                                value_214 = "test"
                                                                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                                                _stmt_stack[-1].append(value_215)
                                                                value_216 = _Cell(value_215)
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_213, value_216)
                                                                _stmt_stack[-1].append(value_217)
                                                                local_t2p_l77_93acd82ba8_217 = value_217
                                                                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_217)
                                                            with _roots.heap.statement_context:
                                                                value_219 = local_t2p_l76_7abea40ec6_210
                                                                value_220 = _Cell(value_219)
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = local_t2p_l77_93acd82ba8_217
                                                                value_222 = _Cell(value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_220, value_222)
                                                                _stmt_stack[-1].append(value_223)
                                                                local_t2p_l78_74f2c69a00_223 = value_223
                                                                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_223)
                                                            value_225 = local_t2p_l78_74f2c69a00_223
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = local_t2p_l76_7abea40ec6_210
                                                            value_228 = _Cell(value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = local_t2p_l77_93acd82ba8_217
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_231 = local_t2p_l64_adcd6ff785_6.get()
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
                                                                    local_t2p_l79_e582939d8a_236 = _roots.bind(_Cell(value_236))
                                                                value_238 = _roots.keep(local_t2p_l79_e582939d8a_236)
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
                                                                value_245 = "Gautas tipas "
                                                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = _Cell(value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = local_t2p_l69_b7c6e616fa_112
                                                                value_249 = _Cell(value_248)
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = _Cell(value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = _Cell(value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_247, value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = ", o tikėtasi - instanceof "
                                                                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                                                                _stmt_stack[-1].append(value_257)
                                                                value_258 = _Cell(value_257)
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = _Cell(value_259)
                                                                _stmt_stack[-1].append(value_260)
                                                                value_261 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_260, value_261)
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
                                                                value_271 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_258, value_270)
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = _Cell(value_271)
                                                                _stmt_stack[-1].append(value_272)
                                                                value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_255, value_272)
                                                                _stmt_stack[-1].append(value_273)
                                                                raise _Return(value_273)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_274 = "Gautas tipas "
                                                        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = _Cell(value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = local_t2p_l69_b7c6e616fa_112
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
                                                        value_285 = ", o tikėtasi - "
                                                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = _Cell(value_286)
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = local_t2p_l67_c324e1f797_104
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
                                    value_302 = local_t2p_l66_5e235f308e_12
                                    value_303 = value_302 <= 1
                                    if value_303:
                                        def value_304():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            with _roots.heap.statement_context:
                                                value_305 = local_t2p_l64_adcd6ff785_6.get()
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
                                                        value_321 = "Privalo būti "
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
                                                                local_t2p_l80_57d75c6e32_326 = value_326
                                                                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_326)
                                                            with _roots.heap.statement_context:
                                                                value_328 = local_t2p_l80_57d75c6e32_326
                                                                value_329 = _Cell(value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = "stringifyPrimitive"
                                                                value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_329, value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                local_t2p_l81_ac80d6242e_333 = value_333
                                                                _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_333)
                                                            with _roots.heap.statement_context:
                                                                value_335 = local_t2p_l80_57d75c6e32_326
                                                                value_336 = _Cell(value_335)
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = local_t2p_l81_ac80d6242e_333
                                                                value_338 = _Cell(value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_336, value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                local_t2p_l82_620cd159b2_339 = value_339
                                                                _roots.scopes[-1].append(local_t2p_l82_620cd159b2_339)
                                                            value_341 = local_t2p_l82_620cd159b2_339
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = local_t2p_l80_57d75c6e32_326
                                                            value_344 = _Cell(value_343)
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = local_t2p_l81_ac80d6242e_333
                                                            value_346 = _Cell(value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_347 = local_t2p_l64_adcd6ff785_6.get()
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
                                                                    local_t2p_l83_8862fa430a_357 = _roots.bind(_Cell(value_357))
                                                                value_359 = _roots.keep(local_t2p_l83_8862fa430a_357)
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
                                                value_373 = "Privalo būti vienas iš "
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
                                                        local_t2p_l84_b80febd6a6_378 = value_378
                                                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_378)
                                                    with _roots.heap.statement_context:
                                                        value_380 = local_t2p_l84_b80febd6a6_378
                                                        value_381 = _Cell(value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = "joinValues"
                                                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_381, value_384)
                                                        _stmt_stack[-1].append(value_385)
                                                        local_t2p_l85_d19e62c43f_385 = value_385
                                                        _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_385)
                                                    with _roots.heap.statement_context:
                                                        value_387 = local_t2p_l84_b80febd6a6_378
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = local_t2p_l85_d19e62c43f_385
                                                        value_390 = _Cell(value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_388, value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        local_t2p_l86_e42fdd540d_391 = value_391
                                                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_391)
                                                    value_393 = local_t2p_l86_e42fdd540d_391
                                                    value_394 = _Cell(value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = local_t2p_l84_b80febd6a6_378
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = local_t2p_l85_d19e62c43f_385
                                                    value_398 = _Cell(value_397)
                                                    _stmt_stack[-1].append(value_398)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_399 = local_t2p_l64_adcd6ff785_6.get()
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
                                                            local_t2p_l87_b8501ed3b0_407 = _roots.bind(_Cell(value_407))
                                                        value_409 = _roots.keep(local_t2p_l87_b8501ed3b0_407)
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
                                                value_417 = " pasirinkimų"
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
                                    value_423 = local_t2p_l66_5e235f308e_12
                                    value_424 = value_423 <= 2
                                    if value_424:
                                        def value_425():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_426 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_426)
                                                        value_427 = _Cell(False)
                                                        _stmt_stack[-1].append(value_427)
                                                        value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_426, value_427)
                                                        _stmt_stack[-1].append(value_428)
                                                        local_t2p_l88_53a4f681e3_428 = value_428
                                                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_428)
                                                    with _roots.heap.statement_context:
                                                        value_430 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = _Cell(False)
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_430, value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        local_t2p_l89_8ab40717a2_432 = value_432
                                                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_432)
                                                    with _roots.heap.statement_context:
                                                        value_434 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_434)
                                                        value_435 = _Cell(False)
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_434, value_435)
                                                        _stmt_stack[-1].append(value_436)
                                                        local_t2p_l90_7eadb0def4_436 = value_436
                                                        _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_436)
                                                    with _roots.heap.statement_context:
                                                        value_438 = local_t2p_l88_53a4f681e3_428
                                                        value_439 = _Cell(value_438)
                                                        _stmt_stack[-1].append(value_439)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_440 = local_t2p_l60_9f8a8b22eb_2.get()
                                                                _stmt_stack[-1].append(value_440)
                                                                value_441 = _Cell(value_440)
                                                                _stmt_stack[-1].append(value_441)
                                                                value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441)
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = _Cell(value_442)
                                                                _stmt_stack[-1].append(value_443)
                                                                value_444 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_444)
                                                                value_445 = _Cell(value_444)
                                                                _stmt_stack[-1].append(value_445)
                                                                value_446 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_446)
                                                                value_447 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_445, value_446)
                                                                _stmt_stack[-1].append(value_447)
                                                                value_448 = _Cell(value_447)
                                                                _stmt_stack[-1].append(value_448)
                                                                value_449 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_443, value_448)
                                                                _stmt_stack[-1].append(value_449)
                                                                local_t2p_l91_73f9084c56_449 = value_449
                                                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_449)
                                                            value_451 = local_t2p_l91_73f9084c56_449
                                                            value_452 = value_451.tag
                                                            value_453 = value_452 == 0
                                                            value_454 = value_453
                                                            if not value_453:
                                                                value_455 = local_t2p_l91_73f9084c56_449
                                                                value_456 = value_455.tag
                                                                value_457 = value_456 == 1
                                                                value_454 = value_457
                                                            if value_454:
                                                                value_459 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_459)
                                                                value_460 = _Cell(value_459)
                                                                _stmt_stack[-1].append(value_460)
                                                                value_461 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_461)
                                                                value_462 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_460, value_461)
                                                                _stmt_stack[-1].append(value_462)
                                                                value_458 = value_462
                                                            else:
                                                                value_463 = local_t2p_l91_73f9084c56_449
                                                                value_458 = value_463
                                                            value_464 = _roots.keep(value_458)
                                                        value_465 = _Cell(value_464)
                                                        _stmt_stack[-1].append(value_465)
                                                        value_466 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_439, value_465)
                                                    with _roots.heap.statement_context:
                                                        value_467 = local_t2p_l89_8ab40717a2_432
                                                        value_468 = _Cell(value_467)
                                                        _stmt_stack[-1].append(value_468)
                                                        value_469 = local_t2p_l58_6c79e4146d_0.get()
                                                        _stmt_stack[-1].append(value_469)
                                                        value_470 = _Cell(value_469)
                                                        _stmt_stack[-1].append(value_470)
                                                        value_471 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_470)
                                                        _stmt_stack[-1].append(value_471)
                                                        value_472 = _Cell(value_471)
                                                        _stmt_stack[-1].append(value_472)
                                                        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_473)
                                                        value_474 = _Cell(value_473)
                                                        _stmt_stack[-1].append(value_474)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_475 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_475)
                                                                value_476 = _Cell(value_475)
                                                                _stmt_stack[-1].append(value_476)
                                                                value_477 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_477)
                                                                value_478 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_476, value_477)
                                                                _stmt_stack[-1].append(value_478)
                                                                value_479 = _Cell(value_478)
                                                                _stmt_stack[-1].append(value_479)
                                                                value_480 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_lt_js:155")
                                                                _stmt_stack[-1].append(value_480)
                                                                value_481 = _Cell("getUnitTypeFromNumber")
                                                                _stmt_stack[-1].append(value_481)
                                                                value_482 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_482)
                                                                value_483 = _Cell("function getUnitTypeFromNumber(number) {\n    const abs = Math.abs(number);\n    const last = abs % 10;\n    const last2 = abs % 100;\n    if ((last2 >= 11 && last2 <= 19) || last === 0)\n        return \"many\";\n    if (last === 1)\n        return \"one\";\n    return \"few\";\n}")
                                                                _stmt_stack[-1].append(value_483)
                                                                value_484 = _Cell(True)
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = _Cell(True)
                                                                _stmt_stack[-1].append(value_485)
                                                                def value_486():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_486()
                                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102), (state, ))
                                                                value_487 = _roots.keep(value_486())
                                                                value_488 = _Cell(value_487)
                                                                _stmt_stack[-1].append(value_488)
                                                                value_489 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_480, value_481, value_482, value_483, value_484, value_485, value_488)
                                                                _stmt_stack[-1].append(value_489)
                                                                value_490 = _Cell(value_489)
                                                                _stmt_stack[-1].append(value_490)
                                                                value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_491)
                                                                value_492 = _Cell(value_491)
                                                                _stmt_stack[-1].append(value_492)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_493 = _Cell("Number")
                                                                        _stmt_stack[-1].append(value_493)
                                                                        value_494 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_494)
                                                                        value_495 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_493, value_494)
                                                                        _stmt_stack[-1].append(value_495)
                                                                        value_496 = _Cell(value_495)
                                                                        _stmt_stack[-1].append(value_496)
                                                                        value_497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_497)
                                                                        value_498 = _Cell(value_497)
                                                                        _stmt_stack[-1].append(value_498)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_499 = local_t2p_l64_adcd6ff785_6.get()
                                                                                _stmt_stack[-1].append(value_499)
                                                                                value_500 = _Cell(value_499)
                                                                                _stmt_stack[-1].append(value_500)
                                                                                value_501 = _Cell("maximum")
                                                                                _stmt_stack[-1].append(value_501)
                                                                                value_502 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_500, value_501)
                                                                                _stmt_stack[-1].append(value_502)
                                                                                value_503 = _Cell(value_502)
                                                                                _stmt_stack[-1].append(value_503)
                                                                                value_504 = _roots.keep(_Vector([value_503], 1))
                                                                                local_t2p_l92_887e886a3b_504 = _roots.bind(_Cell(value_504))
                                                                            value_506 = _roots.keep(local_t2p_l92_887e886a3b_504)
                                                                            value_507 = value_506
                                                                        value_508 = _Cell(value_507)
                                                                        _stmt_stack[-1].append(value_508)
                                                                        value_509 = _Cell("Number")
                                                                        _stmt_stack[-1].append(value_509)
                                                                        value_510 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_510)
                                                                        value_511 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_496, value_498, value_508, value_509, value_510)
                                                                        _stmt_stack[-1].append(value_511)
                                                                        value_512 = _Cell(value_511)
                                                                        _stmt_stack[-1].append(value_512)
                                                                        value_513 = _roots.keep(_Vector([value_512], 1))
                                                                        local_t2p_l93_bae8f70828_513 = _roots.bind(_Cell(value_513))
                                                                    value_515 = _roots.keep(local_t2p_l93_bae8f70828_513)
                                                                    value_516 = value_515
                                                                value_517 = _Cell(value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = _Cell("getUnitTypeFromNumber")
                                                                _stmt_stack[-1].append(value_518)
                                                                value_519 = _Cell(True)
                                                                _stmt_stack[-1].append(value_519)
                                                                value_520 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_490, value_492, value_517, value_518, value_519)
                                                                _stmt_stack[-1].append(value_520)
                                                                value_521 = _Cell(value_520)
                                                                _stmt_stack[-1].append(value_521)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_522 = local_t2p_l64_adcd6ff785_6.get()
                                                                        _stmt_stack[-1].append(value_522)
                                                                        value_523 = _Cell(value_522)
                                                                        _stmt_stack[-1].append(value_523)
                                                                        value_524 = _Cell("inclusive")
                                                                        _stmt_stack[-1].append(value_524)
                                                                        value_525 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_523, value_524)
                                                                        _stmt_stack[-1].append(value_525)
                                                                        local_t2p_l94_457d2acd90_525 = value_525
                                                                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_525)
                                                                    value_527 = local_t2p_l94_457d2acd90_525
                                                                    value_528 = value_527.tag
                                                                    value_529 = value_528 == 0
                                                                    value_530 = value_529
                                                                    if not value_529:
                                                                        value_531 = local_t2p_l94_457d2acd90_525
                                                                        value_532 = value_531.tag
                                                                        value_533 = value_532 == 1
                                                                        value_530 = value_533
                                                                    if value_530:
                                                                        value_535 = False
                                                                        value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_535,))
                                                                        _stmt_stack[-1].append(value_536)
                                                                        value_534 = value_536
                                                                    else:
                                                                        value_537 = local_t2p_l94_457d2acd90_525
                                                                        value_534 = value_537
                                                                    value_538 = _roots.keep(value_534)
                                                                value_539 = _Cell(value_538)
                                                                _stmt_stack[-1].append(value_539)
                                                                value_540 = "smaller"
                                                                value_541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_540,))
                                                                _stmt_stack[-1].append(value_541)
                                                                value_542 = _Cell(value_541)
                                                                _stmt_stack[-1].append(value_542)
                                                                value_543 = _roots.keep(_Vector([value_479, value_521, value_539, value_542], 4))
                                                                local_t2p_l95_83189293b8_543 = _roots.bind(_Cell(value_543))
                                                            value_545 = _roots.keep(local_t2p_l95_83189293b8_543)
                                                            value_546 = value_545
                                                        value_547 = _Cell(value_546)
                                                        _stmt_stack[-1].append(value_547)
                                                        value_548 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_548)
                                                        value_549 = _Cell(True)
                                                        _stmt_stack[-1].append(value_549)
                                                        value_550 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_472, value_474, value_547, value_548, value_549)
                                                        _stmt_stack[-1].append(value_550)
                                                        value_551 = _Cell(value_550)
                                                        _stmt_stack[-1].append(value_551)
                                                        value_552 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_468, value_551)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_553 = local_t2p_l89_8ab40717a2_432
                                                                value_554 = _Cell(value_553)
                                                                _stmt_stack[-1].append(value_554)
                                                                value_555 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_554)
                                                                _stmt_stack[-1].append(value_555)
                                                                local_t2p_l96_15cb31a92e_555 = value_555
                                                                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_555)
                                                            value_557 = local_t2p_l96_15cb31a92e_555
                                                            value_558 = value_557.tag
                                                            value_559 = value_558 == 0
                                                            value_560 = value_559
                                                            if not value_559:
                                                                value_561 = local_t2p_l96_15cb31a92e_555
                                                                value_562 = value_561.tag
                                                                value_563 = value_562 == 1
                                                                value_560 = value_563
                                                            if value_560:
                                                                value_565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_565)
                                                                value_564 = value_565
                                                            else:
                                                                value_566 = local_t2p_l96_15cb31a92e_555
                                                                value_567 = _Cell(value_566)
                                                                _stmt_stack[-1].append(value_567)
                                                                value_568 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_568)
                                                                value_569 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_567, value_568)
                                                                _stmt_stack[-1].append(value_569)
                                                                value_564 = value_569
                                                            value_570 = _roots.keep(value_564)
                                                        value_571 = _Cell(value_570)
                                                        _stmt_stack[-1].append(value_571)
                                                        value_572 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_571)
                                                        if value_572:
                                                            with _roots.heap.statement_context:
                                                                value_573 = ""
                                                                value_574 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_573,))
                                                                _stmt_stack[-1].append(value_574)
                                                                value_575 = _Cell(value_574)
                                                                _stmt_stack[-1].append(value_575)
                                                                value_576 = state.global____npm_cache_packages_e149b34141797f1bdf_80ceb27e2d.get()
                                                                _stmt_stack[-1].append(value_576)
                                                                value_577 = _Cell(value_576)
                                                                _stmt_stack[-1].append(value_577)
                                                                value_578 = _Cell("capitalizeFirstCharacter")
                                                                _stmt_stack[-1].append(value_578)
                                                                value_579 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_577, value_578)
                                                                _stmt_stack[-1].append(value_579)
                                                                value_580 = _Cell(value_579)
                                                                _stmt_stack[-1].append(value_580)
                                                                value_581 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_581)
                                                                value_582 = _Cell(value_581)
                                                                _stmt_stack[-1].append(value_582)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_583 = local_t2p_l88_53a4f681e3_428
                                                                                value_584 = _Cell(value_583)
                                                                                _stmt_stack[-1].append(value_584)
                                                                                value_585 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_584)
                                                                                _stmt_stack[-1].append(value_585)
                                                                                local_t2p_l97_710aa6b62f_585 = _roots.bind(_Cell(value_585))
                                                                            with _roots.heap.statement_context:
                                                                                while True:
                                                                                    try:
                                                                                        value_587 = True
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    if not value_587:
                                                                                        break
                                                                                    try:
                                                                                        def value_588():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                value_589 = local_t2p_l97_710aa6b62f_585.get()
                                                                                                _stmt_stack[-1].append(value_589)
                                                                                                value_590 = value_589.tag
                                                                                                value_591 = value_590 == 0
                                                                                                value_592 = value_591
                                                                                                if not value_591:
                                                                                                    value_593 = local_t2p_l97_710aa6b62f_585.get()
                                                                                                    _stmt_stack[-1].append(value_593)
                                                                                                    value_594 = value_593.tag
                                                                                                    value_595 = value_594 == 1
                                                                                                    value_592 = value_595
                                                                                                if value_592:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_596 = local_t2p_l64_adcd6ff785_6.get()
                                                                                                        _stmt_stack[-1].append(value_596)
                                                                                                        value_597 = _Cell(value_596)
                                                                                                        _stmt_stack[-1].append(value_597)
                                                                                                        value_598 = _Cell("origin")
                                                                                                        _stmt_stack[-1].append(value_598)
                                                                                                        value_599 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_597, value_598)
                                                                                                        _stmt_stack[-1].append(value_599)
                                                                                                        local_t2p_l97_710aa6b62f_585.value = value_599
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        raise _Break()
                                                                                            with _roots.heap.statement_context:
                                                                                                value_600 = local_t2p_l97_710aa6b62f_585.get()
                                                                                                _stmt_stack[-1].append(value_600)
                                                                                                value_601 = value_600.tag
                                                                                                value_602 = value_601 == 0
                                                                                                value_603 = value_602
                                                                                                if not value_602:
                                                                                                    value_604 = local_t2p_l97_710aa6b62f_585.get()
                                                                                                    _stmt_stack[-1].append(value_604)
                                                                                                    value_605 = value_604.tag
                                                                                                    value_606 = value_605 == 1
                                                                                                    value_603 = value_606
                                                                                                if value_603:
                                                                                                    try:
                                                                                                        value_607 = "reikšmė"
                                                                                                        value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_607,))
                                                                                                        local_t2p_l97_710aa6b62f_585.value = value_608
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        raise _Break()
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Break()
                                                                                        value_588()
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
                                                                            value_609 = local_t2p_l97_710aa6b62f_585.get()
                                                                            _stmt_stack[-1].append(value_609)
                                                                            value_610 = value_609
                                                                        value_611 = _Cell(value_610)
                                                                        _stmt_stack[-1].append(value_611)
                                                                        value_612 = _roots.keep(_Vector([value_611], 1))
                                                                        local_t2p_l98_fb80d8a83a_612 = _roots.bind(_Cell(value_612))
                                                                    value_614 = _roots.keep(local_t2p_l98_fb80d8a83a_612)
                                                                    value_615 = value_614
                                                                value_616 = _Cell(value_615)
                                                                _stmt_stack[-1].append(value_616)
                                                                value_617 = _Cell("capitalizeFirstCharacter")
                                                                _stmt_stack[-1].append(value_617)
                                                                value_618 = _Cell(True)
                                                                _stmt_stack[-1].append(value_618)
                                                                value_619 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_580, value_582, value_616, value_617, value_618)
                                                                _stmt_stack[-1].append(value_619)
                                                                value_620 = _Cell(value_619)
                                                                _stmt_stack[-1].append(value_620)
                                                                value_621 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_620)
                                                                _stmt_stack[-1].append(value_621)
                                                                value_622 = _Cell(value_621)
                                                                _stmt_stack[-1].append(value_622)
                                                                value_623 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_575, value_622)
                                                                _stmt_stack[-1].append(value_623)
                                                                value_624 = _Cell(value_623)
                                                                _stmt_stack[-1].append(value_624)
                                                                value_625 = " "
                                                                value_626 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_625,))
                                                                _stmt_stack[-1].append(value_626)
                                                                value_627 = _Cell(value_626)
                                                                _stmt_stack[-1].append(value_627)
                                                                value_628 = local_t2p_l89_8ab40717a2_432
                                                                value_629 = _Cell(value_628)
                                                                _stmt_stack[-1].append(value_629)
                                                                value_630 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_629)
                                                                _stmt_stack[-1].append(value_630)
                                                                value_631 = _Cell(value_630)
                                                                _stmt_stack[-1].append(value_631)
                                                                value_632 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_632)
                                                                value_633 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_631, value_632)
                                                                _stmt_stack[-1].append(value_633)
                                                                value_634 = _Cell(value_633)
                                                                _stmt_stack[-1].append(value_634)
                                                                value_635 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_634)
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = _Cell(value_635)
                                                                _stmt_stack[-1].append(value_636)
                                                                value_637 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_627, value_636)
                                                                _stmt_stack[-1].append(value_637)
                                                                value_638 = _Cell(value_637)
                                                                _stmt_stack[-1].append(value_638)
                                                                value_639 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_624, value_638)
                                                                _stmt_stack[-1].append(value_639)
                                                                value_640 = _Cell(value_639)
                                                                _stmt_stack[-1].append(value_640)
                                                                value_641 = " "
                                                                value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_641,))
                                                                _stmt_stack[-1].append(value_642)
                                                                value_643 = _Cell(value_642)
                                                                _stmt_stack[-1].append(value_643)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_644 = local_t2p_l64_adcd6ff785_6.get()
                                                                        _stmt_stack[-1].append(value_644)
                                                                        value_645 = _Cell(value_644)
                                                                        _stmt_stack[-1].append(value_645)
                                                                        value_646 = _Cell("maximum")
                                                                        _stmt_stack[-1].append(value_646)
                                                                        value_647 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_645, value_646)
                                                                        _stmt_stack[-1].append(value_647)
                                                                        local_t2p_l99_92f082e013_647 = value_647
                                                                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_647)
                                                                    with _roots.heap.statement_context:
                                                                        value_649 = local_t2p_l99_92f082e013_647
                                                                        value_650 = _Cell(value_649)
                                                                        _stmt_stack[-1].append(value_650)
                                                                        value_651 = "toString"
                                                                        value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_651,))
                                                                        _stmt_stack[-1].append(value_652)
                                                                        value_653 = _Cell(value_652)
                                                                        _stmt_stack[-1].append(value_653)
                                                                        value_654 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_650, value_653)
                                                                        _stmt_stack[-1].append(value_654)
                                                                        local_t2p_l100_b145b592de_654 = value_654
                                                                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_654)
                                                                    with _roots.heap.statement_context:
                                                                        value_656 = local_t2p_l99_92f082e013_647
                                                                        value_657 = _Cell(value_656)
                                                                        _stmt_stack[-1].append(value_657)
                                                                        value_658 = local_t2p_l100_b145b592de_654
                                                                        value_659 = _Cell(value_658)
                                                                        _stmt_stack[-1].append(value_659)
                                                                        value_660 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_657, value_659)
                                                                        _stmt_stack[-1].append(value_660)
                                                                        local_t2p_l101_11840e347f_660 = value_660
                                                                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_660)
                                                                    value_662 = local_t2p_l101_11840e347f_660
                                                                    value_663 = _Cell(value_662)
                                                                    _stmt_stack[-1].append(value_663)
                                                                    value_664 = local_t2p_l99_92f082e013_647
                                                                    value_665 = _Cell(value_664)
                                                                    _stmt_stack[-1].append(value_665)
                                                                    value_666 = local_t2p_l100_b145b592de_654
                                                                    value_667 = _Cell(value_666)
                                                                    _stmt_stack[-1].append(value_667)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_668 = _Vector([], 0)
                                                                            local_t2p_l102_cfdbf1cea5_668 = _roots.bind(_Cell(value_668))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_670 = _roots.keep(local_t2p_l102_cfdbf1cea5_668)
                                                                        value_671 = value_670
                                                                    value_672 = _Cell(value_671)
                                                                    _stmt_stack[-1].append(value_672)
                                                                    value_673 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_663, value_665, value_667, value_672)
                                                                    _stmt_stack[-1].append(value_673)
                                                                    value_674 = value_673
                                                                value_675 = _Cell(value_674)
                                                                _stmt_stack[-1].append(value_675)
                                                                value_676 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_675)
                                                                _stmt_stack[-1].append(value_676)
                                                                value_677 = _Cell(value_676)
                                                                _stmt_stack[-1].append(value_677)
                                                                value_678 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_643, value_677)
                                                                _stmt_stack[-1].append(value_678)
                                                                value_679 = _Cell(value_678)
                                                                _stmt_stack[-1].append(value_679)
                                                                value_680 = " "
                                                                value_681 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_680,))
                                                                _stmt_stack[-1].append(value_681)
                                                                value_682 = _Cell(value_681)
                                                                _stmt_stack[-1].append(value_682)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_683 = local_t2p_l89_8ab40717a2_432
                                                                        value_684 = _Cell(value_683)
                                                                        _stmt_stack[-1].append(value_684)
                                                                        value_685 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_684)
                                                                        _stmt_stack[-1].append(value_685)
                                                                        value_686 = _Cell(value_685)
                                                                        _stmt_stack[-1].append(value_686)
                                                                        value_687 = _Cell("unit")
                                                                        _stmt_stack[-1].append(value_687)
                                                                        value_688 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_686, value_687)
                                                                        _stmt_stack[-1].append(value_688)
                                                                        local_t2p_l103_c6600a5705_688 = value_688
                                                                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_688)
                                                                    value_690 = local_t2p_l103_c6600a5705_688
                                                                    value_691 = value_690.tag
                                                                    value_692 = value_691 == 0
                                                                    value_693 = value_692
                                                                    if not value_692:
                                                                        value_694 = local_t2p_l103_c6600a5705_688
                                                                        value_695 = value_694.tag
                                                                        value_696 = value_695 == 1
                                                                        value_693 = value_696
                                                                    if value_693:
                                                                        value_698 = "elementų"
                                                                        value_699 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_698,))
                                                                        _stmt_stack[-1].append(value_699)
                                                                        value_697 = value_699
                                                                    else:
                                                                        value_700 = local_t2p_l103_c6600a5705_688
                                                                        value_697 = value_700
                                                                    value_701 = _roots.keep(value_697)
                                                                value_702 = _Cell(value_701)
                                                                _stmt_stack[-1].append(value_702)
                                                                value_703 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_702)
                                                                _stmt_stack[-1].append(value_703)
                                                                value_704 = _Cell(value_703)
                                                                _stmt_stack[-1].append(value_704)
                                                                value_705 = ""
                                                                value_706 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_705,))
                                                                _stmt_stack[-1].append(value_706)
                                                                value_707 = _Cell(value_706)
                                                                _stmt_stack[-1].append(value_707)
                                                                value_708 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_704, value_707)
                                                                _stmt_stack[-1].append(value_708)
                                                                value_709 = _Cell(value_708)
                                                                _stmt_stack[-1].append(value_709)
                                                                value_710 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_682, value_709)
                                                                _stmt_stack[-1].append(value_710)
                                                                value_711 = _Cell(value_710)
                                                                _stmt_stack[-1].append(value_711)
                                                                value_712 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_679, value_711)
                                                                _stmt_stack[-1].append(value_712)
                                                                value_713 = _Cell(value_712)
                                                                _stmt_stack[-1].append(value_713)
                                                                value_714 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_640, value_713)
                                                                _stmt_stack[-1].append(value_714)
                                                                raise _Return(value_714)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_715 = local_t2p_l90_7eadb0def4_436
                                                        value_716 = _Cell(value_715)
                                                        _stmt_stack[-1].append(value_716)
                                                        value_717 = local_t2p_l64_adcd6ff785_6.get()
                                                        _stmt_stack[-1].append(value_717)
                                                        value_718 = _Cell(value_717)
                                                        _stmt_stack[-1].append(value_718)
                                                        value_719 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_719)
                                                        value_720 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_718, value_719)
                                                        _stmt_stack[-1].append(value_720)
                                                        value_721 = _Cell(value_720)
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_721)
                                                        if value_722:
                                                            value_724 = "ne didesnis kaip"
                                                            value_725 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_724,))
                                                            _stmt_stack[-1].append(value_725)
                                                            value_723 = value_725
                                                        else:
                                                            value_726 = "mažesnis kaip"
                                                            value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_726,))
                                                            _stmt_stack[-1].append(value_727)
                                                            value_723 = value_727
                                                        value_728 = _Cell(value_723)
                                                        _stmt_stack[-1].append(value_728)
                                                        value_729 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_716, value_728)
                                                    with _roots.heap.statement_context:
                                                        value_730 = ""
                                                        value_731 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_730,))
                                                        _stmt_stack[-1].append(value_731)
                                                        value_732 = _Cell(value_731)
                                                        _stmt_stack[-1].append(value_732)
                                                        value_733 = state.global____npm_cache_packages_e149b34141797f1bdf_80ceb27e2d.get()
                                                        _stmt_stack[-1].append(value_733)
                                                        value_734 = _Cell(value_733)
                                                        _stmt_stack[-1].append(value_734)
                                                        value_735 = _Cell("capitalizeFirstCharacter")
                                                        _stmt_stack[-1].append(value_735)
                                                        value_736 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_734, value_735)
                                                        _stmt_stack[-1].append(value_736)
                                                        value_737 = _Cell(value_736)
                                                        _stmt_stack[-1].append(value_737)
                                                        value_738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_738)
                                                        value_739 = _Cell(value_738)
                                                        _stmt_stack[-1].append(value_739)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_740 = local_t2p_l88_53a4f681e3_428
                                                                        value_741 = _Cell(value_740)
                                                                        _stmt_stack[-1].append(value_741)
                                                                        value_742 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_741)
                                                                        _stmt_stack[-1].append(value_742)
                                                                        local_t2p_l104_7e36effbcb_742 = _roots.bind(_Cell(value_742))
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_744 = True
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_744:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_745 = local_t2p_l104_7e36effbcb_742.get()
                                                                                    _stmt_stack[-1].append(value_745)
                                                                                    value_746 = value_745.tag
                                                                                    value_747 = value_746 == 0
                                                                                    value_748 = value_747
                                                                                    if not value_747:
                                                                                        value_749 = local_t2p_l104_7e36effbcb_742.get()
                                                                                        _stmt_stack[-1].append(value_749)
                                                                                        value_750 = value_749.tag
                                                                                        value_751 = value_750 == 1
                                                                                        value_748 = value_751
                                                                                    if value_748:
                                                                                        def value_752():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                value_753 = local_t2p_l64_adcd6ff785_6.get()
                                                                                                _stmt_stack[-1].append(value_753)
                                                                                                value_754 = _Cell(value_753)
                                                                                                _stmt_stack[-1].append(value_754)
                                                                                                value_755 = _Cell("origin")
                                                                                                _stmt_stack[-1].append(value_755)
                                                                                                value_756 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_754, value_755)
                                                                                                _stmt_stack[-1].append(value_756)
                                                                                                local_t2p_l104_7e36effbcb_742.value = value_756
                                                                                        value_752()
                                                                                    else:
                                                                                        def value_757():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Break()
                                                                                        value_757()
                                                                                with _roots.heap.statement_context:
                                                                                    value_758 = local_t2p_l104_7e36effbcb_742.get()
                                                                                    _stmt_stack[-1].append(value_758)
                                                                                    value_759 = value_758.tag
                                                                                    value_760 = value_759 == 0
                                                                                    value_761 = value_760
                                                                                    if not value_760:
                                                                                        value_762 = local_t2p_l104_7e36effbcb_742.get()
                                                                                        _stmt_stack[-1].append(value_762)
                                                                                        value_763 = value_762.tag
                                                                                        value_764 = value_763 == 1
                                                                                        value_761 = value_764
                                                                                    if value_761:
                                                                                        def value_765():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            try:
                                                                                                value_766 = "reikšmė"
                                                                                                value_767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_766,))
                                                                                                local_t2p_l104_7e36effbcb_742.value = value_767
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_765()
                                                                                    else:
                                                                                        def value_768():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Break()
                                                                                        value_768()
                                                                                with _roots.heap.statement_context:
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
                                                                    value_769 = local_t2p_l104_7e36effbcb_742.get()
                                                                    _stmt_stack[-1].append(value_769)
                                                                    value_770 = value_769
                                                                value_771 = _Cell(value_770)
                                                                _stmt_stack[-1].append(value_771)
                                                                value_772 = _roots.keep(_Vector([value_771], 1))
                                                                local_t2p_l105_94afa48e74_772 = _roots.bind(_Cell(value_772))
                                                            value_774 = _roots.keep(local_t2p_l105_94afa48e74_772)
                                                            value_775 = value_774
                                                        value_776 = _Cell(value_775)
                                                        _stmt_stack[-1].append(value_776)
                                                        value_777 = _Cell("capitalizeFirstCharacter")
                                                        _stmt_stack[-1].append(value_777)
                                                        value_778 = _Cell(True)
                                                        _stmt_stack[-1].append(value_778)
                                                        value_779 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_737, value_739, value_776, value_777, value_778)
                                                        _stmt_stack[-1].append(value_779)
                                                        value_780 = _Cell(value_779)
                                                        _stmt_stack[-1].append(value_780)
                                                        value_781 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_780)
                                                        _stmt_stack[-1].append(value_781)
                                                        value_782 = _Cell(value_781)
                                                        _stmt_stack[-1].append(value_782)
                                                        value_783 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_732, value_782)
                                                        _stmt_stack[-1].append(value_783)
                                                        value_784 = _Cell(value_783)
                                                        _stmt_stack[-1].append(value_784)
                                                        value_785 = " turi būti "
                                                        value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_785,))
                                                        _stmt_stack[-1].append(value_786)
                                                        value_787 = _Cell(value_786)
                                                        _stmt_stack[-1].append(value_787)
                                                        value_788 = local_t2p_l90_7eadb0def4_436
                                                        value_789 = _Cell(value_788)
                                                        _stmt_stack[-1].append(value_789)
                                                        value_790 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_789)
                                                        _stmt_stack[-1].append(value_790)
                                                        value_791 = _Cell(value_790)
                                                        _stmt_stack[-1].append(value_791)
                                                        value_792 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_791)
                                                        _stmt_stack[-1].append(value_792)
                                                        value_793 = _Cell(value_792)
                                                        _stmt_stack[-1].append(value_793)
                                                        value_794 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_787, value_793)
                                                        _stmt_stack[-1].append(value_794)
                                                        value_795 = _Cell(value_794)
                                                        _stmt_stack[-1].append(value_795)
                                                        value_796 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_784, value_795)
                                                        _stmt_stack[-1].append(value_796)
                                                        value_797 = _Cell(value_796)
                                                        _stmt_stack[-1].append(value_797)
                                                        value_798 = " "
                                                        value_799 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_798,))
                                                        _stmt_stack[-1].append(value_799)
                                                        value_800 = _Cell(value_799)
                                                        _stmt_stack[-1].append(value_800)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_801 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_801)
                                                                value_802 = _Cell(value_801)
                                                                _stmt_stack[-1].append(value_802)
                                                                value_803 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_803)
                                                                value_804 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_802, value_803)
                                                                _stmt_stack[-1].append(value_804)
                                                                local_t2p_l106_ce297db04e_804 = value_804
                                                                _roots.scopes[-1].append(local_t2p_l106_ce297db04e_804)
                                                            with _roots.heap.statement_context:
                                                                value_806 = local_t2p_l106_ce297db04e_804
                                                                value_807 = _Cell(value_806)
                                                                _stmt_stack[-1].append(value_807)
                                                                value_808 = "toString"
                                                                value_809 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_808,))
                                                                _stmt_stack[-1].append(value_809)
                                                                value_810 = _Cell(value_809)
                                                                _stmt_stack[-1].append(value_810)
                                                                value_811 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_807, value_810)
                                                                _stmt_stack[-1].append(value_811)
                                                                local_t2p_l107_4e12ac27c8_811 = value_811
                                                                _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_811)
                                                            with _roots.heap.statement_context:
                                                                value_813 = local_t2p_l106_ce297db04e_804
                                                                value_814 = _Cell(value_813)
                                                                _stmt_stack[-1].append(value_814)
                                                                value_815 = local_t2p_l107_4e12ac27c8_811
                                                                value_816 = _Cell(value_815)
                                                                _stmt_stack[-1].append(value_816)
                                                                value_817 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_814, value_816)
                                                                _stmt_stack[-1].append(value_817)
                                                                local_t2p_l108_d9cd7b3475_817 = value_817
                                                                _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_817)
                                                            value_819 = local_t2p_l108_d9cd7b3475_817
                                                            value_820 = _Cell(value_819)
                                                            _stmt_stack[-1].append(value_820)
                                                            value_821 = local_t2p_l106_ce297db04e_804
                                                            value_822 = _Cell(value_821)
                                                            _stmt_stack[-1].append(value_822)
                                                            value_823 = local_t2p_l107_4e12ac27c8_811
                                                            value_824 = _Cell(value_823)
                                                            _stmt_stack[-1].append(value_824)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_825 = _Vector([], 0)
                                                                    local_t2p_l109_9cb708f1bd_825 = _roots.bind(_Cell(value_825))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_827 = _roots.keep(local_t2p_l109_9cb708f1bd_825)
                                                                value_828 = value_827
                                                            value_829 = _Cell(value_828)
                                                            _stmt_stack[-1].append(value_829)
                                                            value_830 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_820, value_822, value_824, value_829)
                                                            _stmt_stack[-1].append(value_830)
                                                            value_831 = value_830
                                                        value_832 = _Cell(value_831)
                                                        _stmt_stack[-1].append(value_832)
                                                        value_833 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_832)
                                                        _stmt_stack[-1].append(value_833)
                                                        value_834 = _Cell(value_833)
                                                        _stmt_stack[-1].append(value_834)
                                                        value_835 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_800, value_834)
                                                        _stmt_stack[-1].append(value_835)
                                                        value_836 = _Cell(value_835)
                                                        _stmt_stack[-1].append(value_836)
                                                        value_837 = " "
                                                        value_838 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_837,))
                                                        _stmt_stack[-1].append(value_838)
                                                        value_839 = _Cell(value_838)
                                                        _stmt_stack[-1].append(value_839)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_840 = local_t2p_l89_8ab40717a2_432
                                                                value_841 = _Cell(value_840)
                                                                _stmt_stack[-1].append(value_841)
                                                                value_842 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_841)
                                                                _stmt_stack[-1].append(value_842)
                                                                local_t2p_l110_ea352cdc7a_842 = value_842
                                                                _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_842)
                                                            value_844 = local_t2p_l110_ea352cdc7a_842
                                                            value_845 = value_844.tag
                                                            value_846 = value_845 == 0
                                                            value_847 = value_846
                                                            if not value_846:
                                                                value_848 = local_t2p_l110_ea352cdc7a_842
                                                                value_849 = value_848.tag
                                                                value_850 = value_849 == 1
                                                                value_847 = value_850
                                                            if value_847:
                                                                value_852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_852)
                                                                value_851 = value_852
                                                            else:
                                                                value_853 = local_t2p_l110_ea352cdc7a_842
                                                                value_854 = _Cell(value_853)
                                                                _stmt_stack[-1].append(value_854)
                                                                value_855 = _Cell("unit")
                                                                _stmt_stack[-1].append(value_855)
                                                                value_856 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_854, value_855)
                                                                _stmt_stack[-1].append(value_856)
                                                                value_851 = value_856
                                                            value_857 = _roots.keep(value_851)
                                                        value_858 = _Cell(value_857)
                                                        _stmt_stack[-1].append(value_858)
                                                        value_859 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_858)
                                                        _stmt_stack[-1].append(value_859)
                                                        value_860 = _Cell(value_859)
                                                        _stmt_stack[-1].append(value_860)
                                                        value_861 = ""
                                                        value_862 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_861,))
                                                        _stmt_stack[-1].append(value_862)
                                                        value_863 = _Cell(value_862)
                                                        _stmt_stack[-1].append(value_863)
                                                        value_864 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_860, value_863)
                                                        _stmt_stack[-1].append(value_864)
                                                        value_865 = _Cell(value_864)
                                                        _stmt_stack[-1].append(value_865)
                                                        value_866 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_839, value_865)
                                                        _stmt_stack[-1].append(value_866)
                                                        value_867 = _Cell(value_866)
                                                        _stmt_stack[-1].append(value_867)
                                                        value_868 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_836, value_867)
                                                        _stmt_stack[-1].append(value_868)
                                                        value_869 = _Cell(value_868)
                                                        _stmt_stack[-1].append(value_869)
                                                        value_870 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_797, value_869)
                                                        _stmt_stack[-1].append(value_870)
                                                        raise _Return(value_870)
                                        value_425()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_871 = local_t2p_l66_5e235f308e_12
                                    value_872 = value_871 <= 3
                                    if value_872:
                                        def value_873():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_874 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_874)
                                                        value_875 = _Cell(False)
                                                        _stmt_stack[-1].append(value_875)
                                                        value_876 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_874, value_875)
                                                        _stmt_stack[-1].append(value_876)
                                                        local_t2p_l111_90fcc95819_876 = value_876
                                                        _roots.scopes[-1].append(local_t2p_l111_90fcc95819_876)
                                                    with _roots.heap.statement_context:
                                                        value_878 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_878)
                                                        value_879 = _Cell(False)
                                                        _stmt_stack[-1].append(value_879)
                                                        value_880 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_878, value_879)
                                                        _stmt_stack[-1].append(value_880)
                                                        local_t2p_l112_d2555c70f0_880 = value_880
                                                        _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_880)
                                                    with _roots.heap.statement_context:
                                                        value_882 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_882)
                                                        value_883 = _Cell(False)
                                                        _stmt_stack[-1].append(value_883)
                                                        value_884 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_882, value_883)
                                                        _stmt_stack[-1].append(value_884)
                                                        local_t2p_l113_2af19f2002_884 = value_884
                                                        _roots.scopes[-1].append(local_t2p_l113_2af19f2002_884)
                                                    with _roots.heap.statement_context:
                                                        value_886 = local_t2p_l111_90fcc95819_876
                                                        value_887 = _Cell(value_886)
                                                        _stmt_stack[-1].append(value_887)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_888 = local_t2p_l60_9f8a8b22eb_2.get()
                                                                _stmt_stack[-1].append(value_888)
                                                                value_889 = _Cell(value_888)
                                                                _stmt_stack[-1].append(value_889)
                                                                value_890 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_889)
                                                                _stmt_stack[-1].append(value_890)
                                                                value_891 = _Cell(value_890)
                                                                _stmt_stack[-1].append(value_891)
                                                                value_892 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_892)
                                                                value_893 = _Cell(value_892)
                                                                _stmt_stack[-1].append(value_893)
                                                                value_894 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_894)
                                                                value_895 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_893, value_894)
                                                                _stmt_stack[-1].append(value_895)
                                                                value_896 = _Cell(value_895)
                                                                _stmt_stack[-1].append(value_896)
                                                                value_897 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_891, value_896)
                                                                _stmt_stack[-1].append(value_897)
                                                                local_t2p_l114_c1b047f1d0_897 = value_897
                                                                _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_897)
                                                            value_899 = local_t2p_l114_c1b047f1d0_897
                                                            value_900 = value_899.tag
                                                            value_901 = value_900 == 0
                                                            value_902 = value_901
                                                            if not value_901:
                                                                value_903 = local_t2p_l114_c1b047f1d0_897
                                                                value_904 = value_903.tag
                                                                value_905 = value_904 == 1
                                                                value_902 = value_905
                                                            if value_902:
                                                                value_907 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_907)
                                                                value_908 = _Cell(value_907)
                                                                _stmt_stack[-1].append(value_908)
                                                                value_909 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_909)
                                                                value_910 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_908, value_909)
                                                                _stmt_stack[-1].append(value_910)
                                                                value_906 = value_910
                                                            else:
                                                                value_911 = local_t2p_l114_c1b047f1d0_897
                                                                value_906 = value_911
                                                            value_912 = _roots.keep(value_906)
                                                        value_913 = _Cell(value_912)
                                                        _stmt_stack[-1].append(value_913)
                                                        value_914 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_887, value_913)
                                                    with _roots.heap.statement_context:
                                                        value_915 = local_t2p_l112_d2555c70f0_880
                                                        value_916 = _Cell(value_915)
                                                        _stmt_stack[-1].append(value_916)
                                                        value_917 = local_t2p_l58_6c79e4146d_0.get()
                                                        _stmt_stack[-1].append(value_917)
                                                        value_918 = _Cell(value_917)
                                                        _stmt_stack[-1].append(value_918)
                                                        value_919 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_918)
                                                        _stmt_stack[-1].append(value_919)
                                                        value_920 = _Cell(value_919)
                                                        _stmt_stack[-1].append(value_920)
                                                        value_921 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_921)
                                                        value_922 = _Cell(value_921)
                                                        _stmt_stack[-1].append(value_922)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_923 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_923)
                                                                value_924 = _Cell(value_923)
                                                                _stmt_stack[-1].append(value_924)
                                                                value_925 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_925)
                                                                value_926 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_924, value_925)
                                                                _stmt_stack[-1].append(value_926)
                                                                value_927 = _Cell(value_926)
                                                                _stmt_stack[-1].append(value_927)
                                                                value_928 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_lt_js:155")
                                                                _stmt_stack[-1].append(value_928)
                                                                value_929 = _Cell("getUnitTypeFromNumber")
                                                                _stmt_stack[-1].append(value_929)
                                                                value_930 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_930)
                                                                value_931 = _Cell("function getUnitTypeFromNumber(number) {\n    const abs = Math.abs(number);\n    const last = abs % 10;\n    const last2 = abs % 100;\n    if ((last2 >= 11 && last2 <= 19) || last === 0)\n        return \"many\";\n    if (last === 1)\n        return \"one\";\n    return \"few\";\n}")
                                                                _stmt_stack[-1].append(value_931)
                                                                value_932 = _Cell(True)
                                                                _stmt_stack[-1].append(value_932)
                                                                value_933 = _Cell(True)
                                                                _stmt_stack[-1].append(value_933)
                                                                def value_934():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_934()
                                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9417e8d102), (state, ))
                                                                value_935 = _roots.keep(value_934())
                                                                value_936 = _Cell(value_935)
                                                                _stmt_stack[-1].append(value_936)
                                                                value_937 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_928, value_929, value_930, value_931, value_932, value_933, value_936)
                                                                _stmt_stack[-1].append(value_937)
                                                                value_938 = _Cell(value_937)
                                                                _stmt_stack[-1].append(value_938)
                                                                value_939 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_939)
                                                                value_940 = _Cell(value_939)
                                                                _stmt_stack[-1].append(value_940)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_941 = _Cell("Number")
                                                                        _stmt_stack[-1].append(value_941)
                                                                        value_942 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_942)
                                                                        value_943 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_941, value_942)
                                                                        _stmt_stack[-1].append(value_943)
                                                                        value_944 = _Cell(value_943)
                                                                        _stmt_stack[-1].append(value_944)
                                                                        value_945 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_945)
                                                                        value_946 = _Cell(value_945)
                                                                        _stmt_stack[-1].append(value_946)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_947 = local_t2p_l64_adcd6ff785_6.get()
                                                                                _stmt_stack[-1].append(value_947)
                                                                                value_948 = _Cell(value_947)
                                                                                _stmt_stack[-1].append(value_948)
                                                                                value_949 = _Cell("minimum")
                                                                                _stmt_stack[-1].append(value_949)
                                                                                value_950 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_948, value_949)
                                                                                _stmt_stack[-1].append(value_950)
                                                                                value_951 = _Cell(value_950)
                                                                                _stmt_stack[-1].append(value_951)
                                                                                value_952 = _roots.keep(_Vector([value_951], 1))
                                                                                local_t2p_l115_7d3eede67d_952 = _roots.bind(_Cell(value_952))
                                                                            value_954 = _roots.keep(local_t2p_l115_7d3eede67d_952)
                                                                            value_955 = value_954
                                                                        value_956 = _Cell(value_955)
                                                                        _stmt_stack[-1].append(value_956)
                                                                        value_957 = _Cell("Number")
                                                                        _stmt_stack[-1].append(value_957)
                                                                        value_958 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_958)
                                                                        value_959 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_944, value_946, value_956, value_957, value_958)
                                                                        _stmt_stack[-1].append(value_959)
                                                                        value_960 = _Cell(value_959)
                                                                        _stmt_stack[-1].append(value_960)
                                                                        value_961 = _roots.keep(_Vector([value_960], 1))
                                                                        local_t2p_l116_1b5eaeac14_961 = _roots.bind(_Cell(value_961))
                                                                    value_963 = _roots.keep(local_t2p_l116_1b5eaeac14_961)
                                                                    value_964 = value_963
                                                                value_965 = _Cell(value_964)
                                                                _stmt_stack[-1].append(value_965)
                                                                value_966 = _Cell("getUnitTypeFromNumber")
                                                                _stmt_stack[-1].append(value_966)
                                                                value_967 = _Cell(True)
                                                                _stmt_stack[-1].append(value_967)
                                                                value_968 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_938, value_940, value_965, value_966, value_967)
                                                                _stmt_stack[-1].append(value_968)
                                                                value_969 = _Cell(value_968)
                                                                _stmt_stack[-1].append(value_969)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_970 = local_t2p_l64_adcd6ff785_6.get()
                                                                        _stmt_stack[-1].append(value_970)
                                                                        value_971 = _Cell(value_970)
                                                                        _stmt_stack[-1].append(value_971)
                                                                        value_972 = _Cell("inclusive")
                                                                        _stmt_stack[-1].append(value_972)
                                                                        value_973 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_971, value_972)
                                                                        _stmt_stack[-1].append(value_973)
                                                                        local_t2p_l117_eddef7ff3e_973 = value_973
                                                                        _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_973)
                                                                    value_975 = local_t2p_l117_eddef7ff3e_973
                                                                    value_976 = value_975.tag
                                                                    value_977 = value_976 == 0
                                                                    value_978 = value_977
                                                                    if not value_977:
                                                                        value_979 = local_t2p_l117_eddef7ff3e_973
                                                                        value_980 = value_979.tag
                                                                        value_981 = value_980 == 1
                                                                        value_978 = value_981
                                                                    if value_978:
                                                                        value_983 = False
                                                                        value_984 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_983,))
                                                                        _stmt_stack[-1].append(value_984)
                                                                        value_982 = value_984
                                                                    else:
                                                                        value_985 = local_t2p_l117_eddef7ff3e_973
                                                                        value_982 = value_985
                                                                    value_986 = _roots.keep(value_982)
                                                                value_987 = _Cell(value_986)
                                                                _stmt_stack[-1].append(value_987)
                                                                value_988 = "bigger"
                                                                value_989 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_988,))
                                                                _stmt_stack[-1].append(value_989)
                                                                value_990 = _Cell(value_989)
                                                                _stmt_stack[-1].append(value_990)
                                                                value_991 = _roots.keep(_Vector([value_927, value_969, value_987, value_990], 4))
                                                                local_t2p_l118_0f6ac37989_991 = _roots.bind(_Cell(value_991))
                                                            value_993 = _roots.keep(local_t2p_l118_0f6ac37989_991)
                                                            value_994 = value_993
                                                        value_995 = _Cell(value_994)
                                                        _stmt_stack[-1].append(value_995)
                                                        value_996 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_996)
                                                        value_997 = _Cell(True)
                                                        _stmt_stack[-1].append(value_997)
                                                        value_998 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_920, value_922, value_995, value_996, value_997)
                                                        _stmt_stack[-1].append(value_998)
                                                        value_999 = _Cell(value_998)
                                                        _stmt_stack[-1].append(value_999)
                                                        value_1000 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_916, value_999)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1001 = local_t2p_l112_d2555c70f0_880
                                                                value_1002 = _Cell(value_1001)
                                                                _stmt_stack[-1].append(value_1002)
                                                                value_1003 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1002)
                                                                _stmt_stack[-1].append(value_1003)
                                                                local_t2p_l119_ee62bc8e3f_1003 = value_1003
                                                                _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_1003)
                                                            value_1005 = local_t2p_l119_ee62bc8e3f_1003
                                                            value_1006 = value_1005.tag
                                                            value_1007 = value_1006 == 0
                                                            value_1008 = value_1007
                                                            if not value_1007:
                                                                value_1009 = local_t2p_l119_ee62bc8e3f_1003
                                                                value_1010 = value_1009.tag
                                                                value_1011 = value_1010 == 1
                                                                value_1008 = value_1011
                                                            if value_1008:
                                                                value_1013 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_1013)
                                                                value_1012 = value_1013
                                                            else:
                                                                value_1014 = local_t2p_l119_ee62bc8e3f_1003
                                                                value_1015 = _Cell(value_1014)
                                                                _stmt_stack[-1].append(value_1015)
                                                                value_1016 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_1016)
                                                                value_1017 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1015, value_1016)
                                                                _stmt_stack[-1].append(value_1017)
                                                                value_1012 = value_1017
                                                            value_1018 = _roots.keep(value_1012)
                                                        value_1019 = _Cell(value_1018)
                                                        _stmt_stack[-1].append(value_1019)
                                                        value_1020 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1019)
                                                        if value_1020:
                                                            with _roots.heap.statement_context:
                                                                value_1021 = ""
                                                                value_1022 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1021,))
                                                                _stmt_stack[-1].append(value_1022)
                                                                value_1023 = _Cell(value_1022)
                                                                _stmt_stack[-1].append(value_1023)
                                                                value_1024 = state.global____npm_cache_packages_e149b34141797f1bdf_80ceb27e2d.get()
                                                                _stmt_stack[-1].append(value_1024)
                                                                value_1025 = _Cell(value_1024)
                                                                _stmt_stack[-1].append(value_1025)
                                                                value_1026 = _Cell("capitalizeFirstCharacter")
                                                                _stmt_stack[-1].append(value_1026)
                                                                value_1027 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1025, value_1026)
                                                                _stmt_stack[-1].append(value_1027)
                                                                value_1028 = _Cell(value_1027)
                                                                _stmt_stack[-1].append(value_1028)
                                                                value_1029 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_1029)
                                                                value_1030 = _Cell(value_1029)
                                                                _stmt_stack[-1].append(value_1030)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1031 = local_t2p_l111_90fcc95819_876
                                                                                value_1032 = _Cell(value_1031)
                                                                                _stmt_stack[-1].append(value_1032)
                                                                                value_1033 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1032)
                                                                                _stmt_stack[-1].append(value_1033)
                                                                                local_t2p_l120_83e9545801_1033 = _roots.bind(_Cell(value_1033))
                                                                            with _roots.heap.statement_context:
                                                                                while True:
                                                                                    try:
                                                                                        value_1035 = True
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    if not value_1035:
                                                                                        break
                                                                                    try:
                                                                                        def value_1036():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1037 = local_t2p_l120_83e9545801_1033.get()
                                                                                                _stmt_stack[-1].append(value_1037)
                                                                                                value_1038 = value_1037.tag
                                                                                                value_1039 = value_1038 == 0
                                                                                                value_1040 = value_1039
                                                                                                if not value_1039:
                                                                                                    value_1041 = local_t2p_l120_83e9545801_1033.get()
                                                                                                    _stmt_stack[-1].append(value_1041)
                                                                                                    value_1042 = value_1041.tag
                                                                                                    value_1043 = value_1042 == 1
                                                                                                    value_1040 = value_1043
                                                                                                if value_1040:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_1044 = local_t2p_l64_adcd6ff785_6.get()
                                                                                                        _stmt_stack[-1].append(value_1044)
                                                                                                        value_1045 = _Cell(value_1044)
                                                                                                        _stmt_stack[-1].append(value_1045)
                                                                                                        value_1046 = _Cell("origin")
                                                                                                        _stmt_stack[-1].append(value_1046)
                                                                                                        value_1047 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1045, value_1046)
                                                                                                        _stmt_stack[-1].append(value_1047)
                                                                                                        local_t2p_l120_83e9545801_1033.value = value_1047
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        raise _Break()
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1048 = local_t2p_l120_83e9545801_1033.get()
                                                                                                _stmt_stack[-1].append(value_1048)
                                                                                                value_1049 = value_1048.tag
                                                                                                value_1050 = value_1049 == 0
                                                                                                value_1051 = value_1050
                                                                                                if not value_1050:
                                                                                                    value_1052 = local_t2p_l120_83e9545801_1033.get()
                                                                                                    _stmt_stack[-1].append(value_1052)
                                                                                                    value_1053 = value_1052.tag
                                                                                                    value_1054 = value_1053 == 1
                                                                                                    value_1051 = value_1054
                                                                                                if value_1051:
                                                                                                    try:
                                                                                                        value_1055 = "reikšmė"
                                                                                                        value_1056 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1055,))
                                                                                                        local_t2p_l120_83e9545801_1033.value = value_1056
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        raise _Break()
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Break()
                                                                                        value_1036()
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
                                                                            value_1057 = local_t2p_l120_83e9545801_1033.get()
                                                                            _stmt_stack[-1].append(value_1057)
                                                                            value_1058 = value_1057
                                                                        value_1059 = _Cell(value_1058)
                                                                        _stmt_stack[-1].append(value_1059)
                                                                        value_1060 = _roots.keep(_Vector([value_1059], 1))
                                                                        local_t2p_l121_e79894b9e9_1060 = _roots.bind(_Cell(value_1060))
                                                                    value_1062 = _roots.keep(local_t2p_l121_e79894b9e9_1060)
                                                                    value_1063 = value_1062
                                                                value_1064 = _Cell(value_1063)
                                                                _stmt_stack[-1].append(value_1064)
                                                                value_1065 = _Cell("capitalizeFirstCharacter")
                                                                _stmt_stack[-1].append(value_1065)
                                                                value_1066 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1066)
                                                                value_1067 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1028, value_1030, value_1064, value_1065, value_1066)
                                                                _stmt_stack[-1].append(value_1067)
                                                                value_1068 = _Cell(value_1067)
                                                                _stmt_stack[-1].append(value_1068)
                                                                value_1069 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1068)
                                                                _stmt_stack[-1].append(value_1069)
                                                                value_1070 = _Cell(value_1069)
                                                                _stmt_stack[-1].append(value_1070)
                                                                value_1071 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1023, value_1070)
                                                                _stmt_stack[-1].append(value_1071)
                                                                value_1072 = _Cell(value_1071)
                                                                _stmt_stack[-1].append(value_1072)
                                                                value_1073 = " "
                                                                value_1074 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1073,))
                                                                _stmt_stack[-1].append(value_1074)
                                                                value_1075 = _Cell(value_1074)
                                                                _stmt_stack[-1].append(value_1075)
                                                                value_1076 = local_t2p_l112_d2555c70f0_880
                                                                value_1077 = _Cell(value_1076)
                                                                _stmt_stack[-1].append(value_1077)
                                                                value_1078 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1077)
                                                                _stmt_stack[-1].append(value_1078)
                                                                value_1079 = _Cell(value_1078)
                                                                _stmt_stack[-1].append(value_1079)
                                                                value_1080 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_1080)
                                                                value_1081 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1079, value_1080)
                                                                _stmt_stack[-1].append(value_1081)
                                                                value_1082 = _Cell(value_1081)
                                                                _stmt_stack[-1].append(value_1082)
                                                                value_1083 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1082)
                                                                _stmt_stack[-1].append(value_1083)
                                                                value_1084 = _Cell(value_1083)
                                                                _stmt_stack[-1].append(value_1084)
                                                                value_1085 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1075, value_1084)
                                                                _stmt_stack[-1].append(value_1085)
                                                                value_1086 = _Cell(value_1085)
                                                                _stmt_stack[-1].append(value_1086)
                                                                value_1087 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1072, value_1086)
                                                                _stmt_stack[-1].append(value_1087)
                                                                value_1088 = _Cell(value_1087)
                                                                _stmt_stack[-1].append(value_1088)
                                                                value_1089 = " "
                                                                value_1090 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1089,))
                                                                _stmt_stack[-1].append(value_1090)
                                                                value_1091 = _Cell(value_1090)
                                                                _stmt_stack[-1].append(value_1091)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1092 = local_t2p_l64_adcd6ff785_6.get()
                                                                        _stmt_stack[-1].append(value_1092)
                                                                        value_1093 = _Cell(value_1092)
                                                                        _stmt_stack[-1].append(value_1093)
                                                                        value_1094 = _Cell("minimum")
                                                                        _stmt_stack[-1].append(value_1094)
                                                                        value_1095 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1093, value_1094)
                                                                        _stmt_stack[-1].append(value_1095)
                                                                        local_t2p_l122_6062ad4e09_1095 = value_1095
                                                                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_1095)
                                                                    with _roots.heap.statement_context:
                                                                        value_1097 = local_t2p_l122_6062ad4e09_1095
                                                                        value_1098 = _Cell(value_1097)
                                                                        _stmt_stack[-1].append(value_1098)
                                                                        value_1099 = "toString"
                                                                        value_1100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1099,))
                                                                        _stmt_stack[-1].append(value_1100)
                                                                        value_1101 = _Cell(value_1100)
                                                                        _stmt_stack[-1].append(value_1101)
                                                                        value_1102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1098, value_1101)
                                                                        _stmt_stack[-1].append(value_1102)
                                                                        local_t2p_l123_b768544202_1102 = value_1102
                                                                        _roots.scopes[-1].append(local_t2p_l123_b768544202_1102)
                                                                    with _roots.heap.statement_context:
                                                                        value_1104 = local_t2p_l122_6062ad4e09_1095
                                                                        value_1105 = _Cell(value_1104)
                                                                        _stmt_stack[-1].append(value_1105)
                                                                        value_1106 = local_t2p_l123_b768544202_1102
                                                                        value_1107 = _Cell(value_1106)
                                                                        _stmt_stack[-1].append(value_1107)
                                                                        value_1108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1105, value_1107)
                                                                        _stmt_stack[-1].append(value_1108)
                                                                        local_t2p_l124_90f030d837_1108 = value_1108
                                                                        _roots.scopes[-1].append(local_t2p_l124_90f030d837_1108)
                                                                    value_1110 = local_t2p_l124_90f030d837_1108
                                                                    value_1111 = _Cell(value_1110)
                                                                    _stmt_stack[-1].append(value_1111)
                                                                    value_1112 = local_t2p_l122_6062ad4e09_1095
                                                                    value_1113 = _Cell(value_1112)
                                                                    _stmt_stack[-1].append(value_1113)
                                                                    value_1114 = local_t2p_l123_b768544202_1102
                                                                    value_1115 = _Cell(value_1114)
                                                                    _stmt_stack[-1].append(value_1115)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_1116 = _Vector([], 0)
                                                                            local_t2p_l125_dfc203f750_1116 = _roots.bind(_Cell(value_1116))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_1118 = _roots.keep(local_t2p_l125_dfc203f750_1116)
                                                                        value_1119 = value_1118
                                                                    value_1120 = _Cell(value_1119)
                                                                    _stmt_stack[-1].append(value_1120)
                                                                    value_1121 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1111, value_1113, value_1115, value_1120)
                                                                    _stmt_stack[-1].append(value_1121)
                                                                    value_1122 = value_1121
                                                                value_1123 = _Cell(value_1122)
                                                                _stmt_stack[-1].append(value_1123)
                                                                value_1124 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1123)
                                                                _stmt_stack[-1].append(value_1124)
                                                                value_1125 = _Cell(value_1124)
                                                                _stmt_stack[-1].append(value_1125)
                                                                value_1126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1091, value_1125)
                                                                _stmt_stack[-1].append(value_1126)
                                                                value_1127 = _Cell(value_1126)
                                                                _stmt_stack[-1].append(value_1127)
                                                                value_1128 = " "
                                                                value_1129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1128,))
                                                                _stmt_stack[-1].append(value_1129)
                                                                value_1130 = _Cell(value_1129)
                                                                _stmt_stack[-1].append(value_1130)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1131 = local_t2p_l112_d2555c70f0_880
                                                                        value_1132 = _Cell(value_1131)
                                                                        _stmt_stack[-1].append(value_1132)
                                                                        value_1133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1132)
                                                                        _stmt_stack[-1].append(value_1133)
                                                                        value_1134 = _Cell(value_1133)
                                                                        _stmt_stack[-1].append(value_1134)
                                                                        value_1135 = _Cell("unit")
                                                                        _stmt_stack[-1].append(value_1135)
                                                                        value_1136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1134, value_1135)
                                                                        _stmt_stack[-1].append(value_1136)
                                                                        local_t2p_l126_a538c967b7_1136 = value_1136
                                                                        _roots.scopes[-1].append(local_t2p_l126_a538c967b7_1136)
                                                                    value_1138 = local_t2p_l126_a538c967b7_1136
                                                                    value_1139 = value_1138.tag
                                                                    value_1140 = value_1139 == 0
                                                                    value_1141 = value_1140
                                                                    if not value_1140:
                                                                        value_1142 = local_t2p_l126_a538c967b7_1136
                                                                        value_1143 = value_1142.tag
                                                                        value_1144 = value_1143 == 1
                                                                        value_1141 = value_1144
                                                                    if value_1141:
                                                                        value_1146 = "elementų"
                                                                        value_1147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1146,))
                                                                        _stmt_stack[-1].append(value_1147)
                                                                        value_1145 = value_1147
                                                                    else:
                                                                        value_1148 = local_t2p_l126_a538c967b7_1136
                                                                        value_1145 = value_1148
                                                                    value_1149 = _roots.keep(value_1145)
                                                                value_1150 = _Cell(value_1149)
                                                                _stmt_stack[-1].append(value_1150)
                                                                value_1151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1150)
                                                                _stmt_stack[-1].append(value_1151)
                                                                value_1152 = _Cell(value_1151)
                                                                _stmt_stack[-1].append(value_1152)
                                                                value_1153 = ""
                                                                value_1154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1153,))
                                                                _stmt_stack[-1].append(value_1154)
                                                                value_1155 = _Cell(value_1154)
                                                                _stmt_stack[-1].append(value_1155)
                                                                value_1156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1152, value_1155)
                                                                _stmt_stack[-1].append(value_1156)
                                                                value_1157 = _Cell(value_1156)
                                                                _stmt_stack[-1].append(value_1157)
                                                                value_1158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1130, value_1157)
                                                                _stmt_stack[-1].append(value_1158)
                                                                value_1159 = _Cell(value_1158)
                                                                _stmt_stack[-1].append(value_1159)
                                                                value_1160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1127, value_1159)
                                                                _stmt_stack[-1].append(value_1160)
                                                                value_1161 = _Cell(value_1160)
                                                                _stmt_stack[-1].append(value_1161)
                                                                value_1162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1088, value_1161)
                                                                _stmt_stack[-1].append(value_1162)
                                                                raise _Return(value_1162)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1163 = local_t2p_l113_2af19f2002_884
                                                        value_1164 = _Cell(value_1163)
                                                        _stmt_stack[-1].append(value_1164)
                                                        value_1165 = local_t2p_l64_adcd6ff785_6.get()
                                                        _stmt_stack[-1].append(value_1165)
                                                        value_1166 = _Cell(value_1165)
                                                        _stmt_stack[-1].append(value_1166)
                                                        value_1167 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_1167)
                                                        value_1168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1166, value_1167)
                                                        _stmt_stack[-1].append(value_1168)
                                                        value_1169 = _Cell(value_1168)
                                                        _stmt_stack[-1].append(value_1169)
                                                        value_1170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1169)
                                                        if value_1170:
                                                            value_1172 = "ne mažesnis kaip"
                                                            value_1173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1172,))
                                                            _stmt_stack[-1].append(value_1173)
                                                            value_1171 = value_1173
                                                        else:
                                                            value_1174 = "didesnis kaip"
                                                            value_1175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1174,))
                                                            _stmt_stack[-1].append(value_1175)
                                                            value_1171 = value_1175
                                                        value_1176 = _Cell(value_1171)
                                                        _stmt_stack[-1].append(value_1176)
                                                        value_1177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1164, value_1176)
                                                    with _roots.heap.statement_context:
                                                        value_1178 = ""
                                                        value_1179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1178,))
                                                        _stmt_stack[-1].append(value_1179)
                                                        value_1180 = _Cell(value_1179)
                                                        _stmt_stack[-1].append(value_1180)
                                                        value_1181 = state.global____npm_cache_packages_e149b34141797f1bdf_80ceb27e2d.get()
                                                        _stmt_stack[-1].append(value_1181)
                                                        value_1182 = _Cell(value_1181)
                                                        _stmt_stack[-1].append(value_1182)
                                                        value_1183 = _Cell("capitalizeFirstCharacter")
                                                        _stmt_stack[-1].append(value_1183)
                                                        value_1184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1182, value_1183)
                                                        _stmt_stack[-1].append(value_1184)
                                                        value_1185 = _Cell(value_1184)
                                                        _stmt_stack[-1].append(value_1185)
                                                        value_1186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1186)
                                                        value_1187 = _Cell(value_1186)
                                                        _stmt_stack[-1].append(value_1187)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1188 = local_t2p_l111_90fcc95819_876
                                                                        value_1189 = _Cell(value_1188)
                                                                        _stmt_stack[-1].append(value_1189)
                                                                        value_1190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1189)
                                                                        _stmt_stack[-1].append(value_1190)
                                                                        local_t2p_l127_ca7e0756c7_1190 = _roots.bind(_Cell(value_1190))
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_1192 = True
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_1192:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1193 = local_t2p_l127_ca7e0756c7_1190.get()
                                                                                    _stmt_stack[-1].append(value_1193)
                                                                                    value_1194 = value_1193.tag
                                                                                    value_1195 = value_1194 == 0
                                                                                    value_1196 = value_1195
                                                                                    if not value_1195:
                                                                                        value_1197 = local_t2p_l127_ca7e0756c7_1190.get()
                                                                                        _stmt_stack[-1].append(value_1197)
                                                                                        value_1198 = value_1197.tag
                                                                                        value_1199 = value_1198 == 1
                                                                                        value_1196 = value_1199
                                                                                    if value_1196:
                                                                                        def value_1200():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1201 = local_t2p_l64_adcd6ff785_6.get()
                                                                                                _stmt_stack[-1].append(value_1201)
                                                                                                value_1202 = _Cell(value_1201)
                                                                                                _stmt_stack[-1].append(value_1202)
                                                                                                value_1203 = _Cell("origin")
                                                                                                _stmt_stack[-1].append(value_1203)
                                                                                                value_1204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1202, value_1203)
                                                                                                _stmt_stack[-1].append(value_1204)
                                                                                                local_t2p_l127_ca7e0756c7_1190.value = value_1204
                                                                                        value_1200()
                                                                                    else:
                                                                                        def value_1205():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Break()
                                                                                        value_1205()
                                                                                with _roots.heap.statement_context:
                                                                                    value_1206 = local_t2p_l127_ca7e0756c7_1190.get()
                                                                                    _stmt_stack[-1].append(value_1206)
                                                                                    value_1207 = value_1206.tag
                                                                                    value_1208 = value_1207 == 0
                                                                                    value_1209 = value_1208
                                                                                    if not value_1208:
                                                                                        value_1210 = local_t2p_l127_ca7e0756c7_1190.get()
                                                                                        _stmt_stack[-1].append(value_1210)
                                                                                        value_1211 = value_1210.tag
                                                                                        value_1212 = value_1211 == 1
                                                                                        value_1209 = value_1212
                                                                                    if value_1209:
                                                                                        def value_1213():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            try:
                                                                                                value_1214 = "reikšmė"
                                                                                                value_1215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1214,))
                                                                                                local_t2p_l127_ca7e0756c7_1190.value = value_1215
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_1213()
                                                                                    else:
                                                                                        def value_1216():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Break()
                                                                                        value_1216()
                                                                                with _roots.heap.statement_context:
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
                                                                    value_1217 = local_t2p_l127_ca7e0756c7_1190.get()
                                                                    _stmt_stack[-1].append(value_1217)
                                                                    value_1218 = value_1217
                                                                value_1219 = _Cell(value_1218)
                                                                _stmt_stack[-1].append(value_1219)
                                                                value_1220 = _roots.keep(_Vector([value_1219], 1))
                                                                local_t2p_l128_3a025aedb1_1220 = _roots.bind(_Cell(value_1220))
                                                            value_1222 = _roots.keep(local_t2p_l128_3a025aedb1_1220)
                                                            value_1223 = value_1222
                                                        value_1224 = _Cell(value_1223)
                                                        _stmt_stack[-1].append(value_1224)
                                                        value_1225 = _Cell("capitalizeFirstCharacter")
                                                        _stmt_stack[-1].append(value_1225)
                                                        value_1226 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1226)
                                                        value_1227 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1185, value_1187, value_1224, value_1225, value_1226)
                                                        _stmt_stack[-1].append(value_1227)
                                                        value_1228 = _Cell(value_1227)
                                                        _stmt_stack[-1].append(value_1228)
                                                        value_1229 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1228)
                                                        _stmt_stack[-1].append(value_1229)
                                                        value_1230 = _Cell(value_1229)
                                                        _stmt_stack[-1].append(value_1230)
                                                        value_1231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1180, value_1230)
                                                        _stmt_stack[-1].append(value_1231)
                                                        value_1232 = _Cell(value_1231)
                                                        _stmt_stack[-1].append(value_1232)
                                                        value_1233 = " turi būti "
                                                        value_1234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1233,))
                                                        _stmt_stack[-1].append(value_1234)
                                                        value_1235 = _Cell(value_1234)
                                                        _stmt_stack[-1].append(value_1235)
                                                        value_1236 = local_t2p_l113_2af19f2002_884
                                                        value_1237 = _Cell(value_1236)
                                                        _stmt_stack[-1].append(value_1237)
                                                        value_1238 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1237)
                                                        _stmt_stack[-1].append(value_1238)
                                                        value_1239 = _Cell(value_1238)
                                                        _stmt_stack[-1].append(value_1239)
                                                        value_1240 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1239)
                                                        _stmt_stack[-1].append(value_1240)
                                                        value_1241 = _Cell(value_1240)
                                                        _stmt_stack[-1].append(value_1241)
                                                        value_1242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1235, value_1241)
                                                        _stmt_stack[-1].append(value_1242)
                                                        value_1243 = _Cell(value_1242)
                                                        _stmt_stack[-1].append(value_1243)
                                                        value_1244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1232, value_1243)
                                                        _stmt_stack[-1].append(value_1244)
                                                        value_1245 = _Cell(value_1244)
                                                        _stmt_stack[-1].append(value_1245)
                                                        value_1246 = " "
                                                        value_1247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1246,))
                                                        _stmt_stack[-1].append(value_1247)
                                                        value_1248 = _Cell(value_1247)
                                                        _stmt_stack[-1].append(value_1248)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1249 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_1249)
                                                                value_1250 = _Cell(value_1249)
                                                                _stmt_stack[-1].append(value_1250)
                                                                value_1251 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_1251)
                                                                value_1252 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1250, value_1251)
                                                                _stmt_stack[-1].append(value_1252)
                                                                local_t2p_l129_56603719a4_1252 = value_1252
                                                                _roots.scopes[-1].append(local_t2p_l129_56603719a4_1252)
                                                            with _roots.heap.statement_context:
                                                                value_1254 = local_t2p_l129_56603719a4_1252
                                                                value_1255 = _Cell(value_1254)
                                                                _stmt_stack[-1].append(value_1255)
                                                                value_1256 = "toString"
                                                                value_1257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1256,))
                                                                _stmt_stack[-1].append(value_1257)
                                                                value_1258 = _Cell(value_1257)
                                                                _stmt_stack[-1].append(value_1258)
                                                                value_1259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1255, value_1258)
                                                                _stmt_stack[-1].append(value_1259)
                                                                local_t2p_l130_57da4bd172_1259 = value_1259
                                                                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_1259)
                                                            with _roots.heap.statement_context:
                                                                value_1261 = local_t2p_l129_56603719a4_1252
                                                                value_1262 = _Cell(value_1261)
                                                                _stmt_stack[-1].append(value_1262)
                                                                value_1263 = local_t2p_l130_57da4bd172_1259
                                                                value_1264 = _Cell(value_1263)
                                                                _stmt_stack[-1].append(value_1264)
                                                                value_1265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1262, value_1264)
                                                                _stmt_stack[-1].append(value_1265)
                                                                local_t2p_l131_8161343142_1265 = value_1265
                                                                _roots.scopes[-1].append(local_t2p_l131_8161343142_1265)
                                                            value_1267 = local_t2p_l131_8161343142_1265
                                                            value_1268 = _Cell(value_1267)
                                                            _stmt_stack[-1].append(value_1268)
                                                            value_1269 = local_t2p_l129_56603719a4_1252
                                                            value_1270 = _Cell(value_1269)
                                                            _stmt_stack[-1].append(value_1270)
                                                            value_1271 = local_t2p_l130_57da4bd172_1259
                                                            value_1272 = _Cell(value_1271)
                                                            _stmt_stack[-1].append(value_1272)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1273 = _Vector([], 0)
                                                                    local_t2p_l132_5f21fb8a24_1273 = _roots.bind(_Cell(value_1273))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1275 = _roots.keep(local_t2p_l132_5f21fb8a24_1273)
                                                                value_1276 = value_1275
                                                            value_1277 = _Cell(value_1276)
                                                            _stmt_stack[-1].append(value_1277)
                                                            value_1278 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1268, value_1270, value_1272, value_1277)
                                                            _stmt_stack[-1].append(value_1278)
                                                            value_1279 = value_1278
                                                        value_1280 = _Cell(value_1279)
                                                        _stmt_stack[-1].append(value_1280)
                                                        value_1281 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1280)
                                                        _stmt_stack[-1].append(value_1281)
                                                        value_1282 = _Cell(value_1281)
                                                        _stmt_stack[-1].append(value_1282)
                                                        value_1283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1248, value_1282)
                                                        _stmt_stack[-1].append(value_1283)
                                                        value_1284 = _Cell(value_1283)
                                                        _stmt_stack[-1].append(value_1284)
                                                        value_1285 = " "
                                                        value_1286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1285,))
                                                        _stmt_stack[-1].append(value_1286)
                                                        value_1287 = _Cell(value_1286)
                                                        _stmt_stack[-1].append(value_1287)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1288 = local_t2p_l112_d2555c70f0_880
                                                                value_1289 = _Cell(value_1288)
                                                                _stmt_stack[-1].append(value_1289)
                                                                value_1290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1289)
                                                                _stmt_stack[-1].append(value_1290)
                                                                local_t2p_l133_93c8fd8dd5_1290 = value_1290
                                                                _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_1290)
                                                            value_1292 = local_t2p_l133_93c8fd8dd5_1290
                                                            value_1293 = value_1292.tag
                                                            value_1294 = value_1293 == 0
                                                            value_1295 = value_1294
                                                            if not value_1294:
                                                                value_1296 = local_t2p_l133_93c8fd8dd5_1290
                                                                value_1297 = value_1296.tag
                                                                value_1298 = value_1297 == 1
                                                                value_1295 = value_1298
                                                            if value_1295:
                                                                value_1300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_1300)
                                                                value_1299 = value_1300
                                                            else:
                                                                value_1301 = local_t2p_l133_93c8fd8dd5_1290
                                                                value_1302 = _Cell(value_1301)
                                                                _stmt_stack[-1].append(value_1302)
                                                                value_1303 = _Cell("unit")
                                                                _stmt_stack[-1].append(value_1303)
                                                                value_1304 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1302, value_1303)
                                                                _stmt_stack[-1].append(value_1304)
                                                                value_1299 = value_1304
                                                            value_1305 = _roots.keep(value_1299)
                                                        value_1306 = _Cell(value_1305)
                                                        _stmt_stack[-1].append(value_1306)
                                                        value_1307 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1306)
                                                        _stmt_stack[-1].append(value_1307)
                                                        value_1308 = _Cell(value_1307)
                                                        _stmt_stack[-1].append(value_1308)
                                                        value_1309 = ""
                                                        value_1310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1309,))
                                                        _stmt_stack[-1].append(value_1310)
                                                        value_1311 = _Cell(value_1310)
                                                        _stmt_stack[-1].append(value_1311)
                                                        value_1312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1308, value_1311)
                                                        _stmt_stack[-1].append(value_1312)
                                                        value_1313 = _Cell(value_1312)
                                                        _stmt_stack[-1].append(value_1313)
                                                        value_1314 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1287, value_1313)
                                                        _stmt_stack[-1].append(value_1314)
                                                        value_1315 = _Cell(value_1314)
                                                        _stmt_stack[-1].append(value_1315)
                                                        value_1316 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1284, value_1315)
                                                        _stmt_stack[-1].append(value_1316)
                                                        value_1317 = _Cell(value_1316)
                                                        _stmt_stack[-1].append(value_1317)
                                                        value_1318 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1245, value_1317)
                                                        _stmt_stack[-1].append(value_1318)
                                                        raise _Return(value_1318)
                                        value_873()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1319 = local_t2p_l66_5e235f308e_12
                                    value_1320 = value_1319 <= 4
                                    if value_1320:
                                        def value_1321():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1322 = _Cell("_issue")
                                                        _stmt_stack[-1].append(value_1322)
                                                        value_1323 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1323)
                                                        value_1324 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1322, value_1323)
                                                        _stmt_stack[-1].append(value_1324)
                                                        local_t2p_l134_a802cd0be7_1324 = value_1324
                                                        _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_1324)
                                                    with _roots.heap.statement_context:
                                                        value_1326 = local_t2p_l134_a802cd0be7_1324
                                                        value_1327 = _Cell(value_1326)
                                                        _stmt_stack[-1].append(value_1327)
                                                        value_1328 = local_t2p_l64_adcd6ff785_6.get()
                                                        _stmt_stack[-1].append(value_1328)
                                                        value_1329 = _Cell(value_1328)
                                                        _stmt_stack[-1].append(value_1329)
                                                        value_1330 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1327, value_1329)
                                                    with _roots.heap.statement_context:
                                                        value_1331 = local_t2p_l134_a802cd0be7_1324
                                                        value_1332 = _Cell(value_1331)
                                                        _stmt_stack[-1].append(value_1332)
                                                        value_1333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1332)
                                                        _stmt_stack[-1].append(value_1333)
                                                        value_1334 = _Cell(value_1333)
                                                        _stmt_stack[-1].append(value_1334)
                                                        value_1335 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1335)
                                                        value_1336 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1334, value_1335)
                                                        _stmt_stack[-1].append(value_1336)
                                                        value_1337 = _Cell(value_1336)
                                                        _stmt_stack[-1].append(value_1337)
                                                        value_1338 = "starts_with"
                                                        value_1339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1338,))
                                                        _stmt_stack[-1].append(value_1339)
                                                        value_1340 = _Cell(value_1339)
                                                        _stmt_stack[-1].append(value_1340)
                                                        value_1341 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1337, value_1340)
                                                        value_1342 = value_1341
                                                        value_1343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1342,))
                                                        _stmt_stack[-1].append(value_1343)
                                                        value_1344 = _Cell(value_1343)
                                                        _stmt_stack[-1].append(value_1344)
                                                        value_1345 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1344)
                                                        if value_1345:
                                                            with _roots.heap.statement_context:
                                                                value_1346 = "Eilutė privalo prasidėti \""
                                                                value_1347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1346,))
                                                                _stmt_stack[-1].append(value_1347)
                                                                value_1348 = _Cell(value_1347)
                                                                _stmt_stack[-1].append(value_1348)
                                                                value_1349 = local_t2p_l134_a802cd0be7_1324
                                                                value_1350 = _Cell(value_1349)
                                                                _stmt_stack[-1].append(value_1350)
                                                                value_1351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1350)
                                                                _stmt_stack[-1].append(value_1351)
                                                                value_1352 = _Cell(value_1351)
                                                                _stmt_stack[-1].append(value_1352)
                                                                value_1353 = _Cell("prefix")
                                                                _stmt_stack[-1].append(value_1353)
                                                                value_1354 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1352, value_1353)
                                                                _stmt_stack[-1].append(value_1354)
                                                                value_1355 = _Cell(value_1354)
                                                                _stmt_stack[-1].append(value_1355)
                                                                value_1356 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1355)
                                                                _stmt_stack[-1].append(value_1356)
                                                                value_1357 = _Cell(value_1356)
                                                                _stmt_stack[-1].append(value_1357)
                                                                value_1358 = "\""
                                                                value_1359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1358,))
                                                                _stmt_stack[-1].append(value_1359)
                                                                value_1360 = _Cell(value_1359)
                                                                _stmt_stack[-1].append(value_1360)
                                                                value_1361 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1357, value_1360)
                                                                _stmt_stack[-1].append(value_1361)
                                                                value_1362 = _Cell(value_1361)
                                                                _stmt_stack[-1].append(value_1362)
                                                                value_1363 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1348, value_1362)
                                                                _stmt_stack[-1].append(value_1363)
                                                                raise _Return(value_1363)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1364 = local_t2p_l134_a802cd0be7_1324
                                                        value_1365 = _Cell(value_1364)
                                                        _stmt_stack[-1].append(value_1365)
                                                        value_1366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1365)
                                                        _stmt_stack[-1].append(value_1366)
                                                        value_1367 = _Cell(value_1366)
                                                        _stmt_stack[-1].append(value_1367)
                                                        value_1368 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1368)
                                                        value_1369 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1367, value_1368)
                                                        _stmt_stack[-1].append(value_1369)
                                                        value_1370 = _Cell(value_1369)
                                                        _stmt_stack[-1].append(value_1370)
                                                        value_1371 = "ends_with"
                                                        value_1372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1371,))
                                                        _stmt_stack[-1].append(value_1372)
                                                        value_1373 = _Cell(value_1372)
                                                        _stmt_stack[-1].append(value_1373)
                                                        value_1374 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1370, value_1373)
                                                        value_1375 = value_1374
                                                        value_1376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1375,))
                                                        _stmt_stack[-1].append(value_1376)
                                                        value_1377 = _Cell(value_1376)
                                                        _stmt_stack[-1].append(value_1377)
                                                        value_1378 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1377)
                                                        if value_1378:
                                                            with _roots.heap.statement_context:
                                                                value_1379 = "Eilutė privalo pasibaigti \""
                                                                value_1380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1379,))
                                                                _stmt_stack[-1].append(value_1380)
                                                                value_1381 = _Cell(value_1380)
                                                                _stmt_stack[-1].append(value_1381)
                                                                value_1382 = local_t2p_l134_a802cd0be7_1324
                                                                value_1383 = _Cell(value_1382)
                                                                _stmt_stack[-1].append(value_1383)
                                                                value_1384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1383)
                                                                _stmt_stack[-1].append(value_1384)
                                                                value_1385 = _Cell(value_1384)
                                                                _stmt_stack[-1].append(value_1385)
                                                                value_1386 = _Cell("suffix")
                                                                _stmt_stack[-1].append(value_1386)
                                                                value_1387 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1385, value_1386)
                                                                _stmt_stack[-1].append(value_1387)
                                                                value_1388 = _Cell(value_1387)
                                                                _stmt_stack[-1].append(value_1388)
                                                                value_1389 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1388)
                                                                _stmt_stack[-1].append(value_1389)
                                                                value_1390 = _Cell(value_1389)
                                                                _stmt_stack[-1].append(value_1390)
                                                                value_1391 = "\""
                                                                value_1392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1391,))
                                                                _stmt_stack[-1].append(value_1392)
                                                                value_1393 = _Cell(value_1392)
                                                                _stmt_stack[-1].append(value_1393)
                                                                value_1394 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1390, value_1393)
                                                                _stmt_stack[-1].append(value_1394)
                                                                value_1395 = _Cell(value_1394)
                                                                _stmt_stack[-1].append(value_1395)
                                                                value_1396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1381, value_1395)
                                                                _stmt_stack[-1].append(value_1396)
                                                                raise _Return(value_1396)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1397 = local_t2p_l134_a802cd0be7_1324
                                                        value_1398 = _Cell(value_1397)
                                                        _stmt_stack[-1].append(value_1398)
                                                        value_1399 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1398)
                                                        _stmt_stack[-1].append(value_1399)
                                                        value_1400 = _Cell(value_1399)
                                                        _stmt_stack[-1].append(value_1400)
                                                        value_1401 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1401)
                                                        value_1402 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1400, value_1401)
                                                        _stmt_stack[-1].append(value_1402)
                                                        value_1403 = _Cell(value_1402)
                                                        _stmt_stack[-1].append(value_1403)
                                                        value_1404 = "includes"
                                                        value_1405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1404,))
                                                        _stmt_stack[-1].append(value_1405)
                                                        value_1406 = _Cell(value_1405)
                                                        _stmt_stack[-1].append(value_1406)
                                                        value_1407 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1403, value_1406)
                                                        value_1408 = value_1407
                                                        value_1409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1408,))
                                                        _stmt_stack[-1].append(value_1409)
                                                        value_1410 = _Cell(value_1409)
                                                        _stmt_stack[-1].append(value_1410)
                                                        value_1411 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1410)
                                                        if value_1411:
                                                            with _roots.heap.statement_context:
                                                                value_1412 = "Eilutė privalo įtraukti \""
                                                                value_1413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1412,))
                                                                _stmt_stack[-1].append(value_1413)
                                                                value_1414 = _Cell(value_1413)
                                                                _stmt_stack[-1].append(value_1414)
                                                                value_1415 = local_t2p_l134_a802cd0be7_1324
                                                                value_1416 = _Cell(value_1415)
                                                                _stmt_stack[-1].append(value_1416)
                                                                value_1417 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1416)
                                                                _stmt_stack[-1].append(value_1417)
                                                                value_1418 = _Cell(value_1417)
                                                                _stmt_stack[-1].append(value_1418)
                                                                value_1419 = _Cell("includes")
                                                                _stmt_stack[-1].append(value_1419)
                                                                value_1420 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1418, value_1419)
                                                                _stmt_stack[-1].append(value_1420)
                                                                value_1421 = _Cell(value_1420)
                                                                _stmt_stack[-1].append(value_1421)
                                                                value_1422 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1421)
                                                                _stmt_stack[-1].append(value_1422)
                                                                value_1423 = _Cell(value_1422)
                                                                _stmt_stack[-1].append(value_1423)
                                                                value_1424 = "\""
                                                                value_1425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1424,))
                                                                _stmt_stack[-1].append(value_1425)
                                                                value_1426 = _Cell(value_1425)
                                                                _stmt_stack[-1].append(value_1426)
                                                                value_1427 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1423, value_1426)
                                                                _stmt_stack[-1].append(value_1427)
                                                                value_1428 = _Cell(value_1427)
                                                                _stmt_stack[-1].append(value_1428)
                                                                value_1429 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1414, value_1428)
                                                                _stmt_stack[-1].append(value_1429)
                                                                raise _Return(value_1429)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1430 = local_t2p_l134_a802cd0be7_1324
                                                        value_1431 = _Cell(value_1430)
                                                        _stmt_stack[-1].append(value_1431)
                                                        value_1432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1431)
                                                        _stmt_stack[-1].append(value_1432)
                                                        value_1433 = _Cell(value_1432)
                                                        _stmt_stack[-1].append(value_1433)
                                                        value_1434 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1434)
                                                        value_1435 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1433, value_1434)
                                                        _stmt_stack[-1].append(value_1435)
                                                        value_1436 = _Cell(value_1435)
                                                        _stmt_stack[-1].append(value_1436)
                                                        value_1437 = "regex"
                                                        value_1438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1437,))
                                                        _stmt_stack[-1].append(value_1438)
                                                        value_1439 = _Cell(value_1438)
                                                        _stmt_stack[-1].append(value_1439)
                                                        value_1440 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1436, value_1439)
                                                        value_1441 = value_1440
                                                        value_1442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1441,))
                                                        _stmt_stack[-1].append(value_1442)
                                                        value_1443 = _Cell(value_1442)
                                                        _stmt_stack[-1].append(value_1443)
                                                        value_1444 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1443)
                                                        if value_1444:
                                                            with _roots.heap.statement_context:
                                                                value_1445 = "Eilutė privalo atitikti "
                                                                value_1446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1445,))
                                                                _stmt_stack[-1].append(value_1446)
                                                                value_1447 = _Cell(value_1446)
                                                                _stmt_stack[-1].append(value_1447)
                                                                value_1448 = local_t2p_l134_a802cd0be7_1324
                                                                value_1449 = _Cell(value_1448)
                                                                _stmt_stack[-1].append(value_1449)
                                                                value_1450 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1449)
                                                                _stmt_stack[-1].append(value_1450)
                                                                value_1451 = _Cell(value_1450)
                                                                _stmt_stack[-1].append(value_1451)
                                                                value_1452 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_1452)
                                                                value_1453 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1451, value_1452)
                                                                _stmt_stack[-1].append(value_1453)
                                                                value_1454 = _Cell(value_1453)
                                                                _stmt_stack[-1].append(value_1454)
                                                                value_1455 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1454)
                                                                _stmt_stack[-1].append(value_1455)
                                                                value_1456 = _Cell(value_1455)
                                                                _stmt_stack[-1].append(value_1456)
                                                                value_1457 = ""
                                                                value_1458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1457,))
                                                                _stmt_stack[-1].append(value_1458)
                                                                value_1459 = _Cell(value_1458)
                                                                _stmt_stack[-1].append(value_1459)
                                                                value_1460 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1456, value_1459)
                                                                _stmt_stack[-1].append(value_1460)
                                                                value_1461 = _Cell(value_1460)
                                                                _stmt_stack[-1].append(value_1461)
                                                                value_1462 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1447, value_1461)
                                                                _stmt_stack[-1].append(value_1462)
                                                                raise _Return(value_1462)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1463 = "Neteisingas "
                                                        value_1464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1463,))
                                                        _stmt_stack[-1].append(value_1464)
                                                        value_1465 = _Cell(value_1464)
                                                        _stmt_stack[-1].append(value_1465)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1466 = local_t2p_l59_1390630493_1.get()
                                                                _stmt_stack[-1].append(value_1466)
                                                                value_1467 = _Cell(value_1466)
                                                                _stmt_stack[-1].append(value_1467)
                                                                value_1468 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1467)
                                                                _stmt_stack[-1].append(value_1468)
                                                                value_1469 = _Cell(value_1468)
                                                                _stmt_stack[-1].append(value_1469)
                                                                value_1470 = local_t2p_l134_a802cd0be7_1324
                                                                value_1471 = _Cell(value_1470)
                                                                _stmt_stack[-1].append(value_1471)
                                                                value_1472 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1471)
                                                                _stmt_stack[-1].append(value_1472)
                                                                value_1473 = _Cell(value_1472)
                                                                _stmt_stack[-1].append(value_1473)
                                                                value_1474 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1474)
                                                                value_1475 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1473, value_1474)
                                                                _stmt_stack[-1].append(value_1475)
                                                                value_1476 = _Cell(value_1475)
                                                                _stmt_stack[-1].append(value_1476)
                                                                value_1477 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1469, value_1476)
                                                                _stmt_stack[-1].append(value_1477)
                                                                local_t2p_l135_096085a258_1477 = value_1477
                                                                _roots.scopes[-1].append(local_t2p_l135_096085a258_1477)
                                                            value_1479 = local_t2p_l135_096085a258_1477
                                                            value_1480 = value_1479.tag
                                                            value_1481 = value_1480 == 0
                                                            value_1482 = value_1481
                                                            if not value_1481:
                                                                value_1483 = local_t2p_l135_096085a258_1477
                                                                value_1484 = value_1483.tag
                                                                value_1485 = value_1484 == 1
                                                                value_1482 = value_1485
                                                            if value_1482:
                                                                value_1487 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_1487)
                                                                value_1488 = _Cell(value_1487)
                                                                _stmt_stack[-1].append(value_1488)
                                                                value_1489 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1489)
                                                                value_1490 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1488, value_1489)
                                                                _stmt_stack[-1].append(value_1490)
                                                                value_1486 = value_1490
                                                            else:
                                                                value_1491 = local_t2p_l135_096085a258_1477
                                                                value_1486 = value_1491
                                                            value_1492 = _roots.keep(value_1486)
                                                        value_1493 = _Cell(value_1492)
                                                        _stmt_stack[-1].append(value_1493)
                                                        value_1494 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1493)
                                                        _stmt_stack[-1].append(value_1494)
                                                        value_1495 = _Cell(value_1494)
                                                        _stmt_stack[-1].append(value_1495)
                                                        value_1496 = ""
                                                        value_1497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1496,))
                                                        _stmt_stack[-1].append(value_1497)
                                                        value_1498 = _Cell(value_1497)
                                                        _stmt_stack[-1].append(value_1498)
                                                        value_1499 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1495, value_1498)
                                                        _stmt_stack[-1].append(value_1499)
                                                        value_1500 = _Cell(value_1499)
                                                        _stmt_stack[-1].append(value_1500)
                                                        value_1501 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1465, value_1500)
                                                        _stmt_stack[-1].append(value_1501)
                                                        raise _Return(value_1501)
                                        value_1321()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1502 = local_t2p_l66_5e235f308e_12
                                    value_1503 = value_1502 <= 5
                                    if value_1503:
                                        def value_1504():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1505 = "Skaičius privalo būti "
                                                value_1506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1505,))
                                                _stmt_stack[-1].append(value_1506)
                                                value_1507 = _Cell(value_1506)
                                                _stmt_stack[-1].append(value_1507)
                                                value_1508 = local_t2p_l64_adcd6ff785_6.get()
                                                _stmt_stack[-1].append(value_1508)
                                                value_1509 = _Cell(value_1508)
                                                _stmt_stack[-1].append(value_1509)
                                                value_1510 = _Cell("divisor")
                                                _stmt_stack[-1].append(value_1510)
                                                value_1511 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1509, value_1510)
                                                _stmt_stack[-1].append(value_1511)
                                                value_1512 = _Cell(value_1511)
                                                _stmt_stack[-1].append(value_1512)
                                                value_1513 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1512)
                                                _stmt_stack[-1].append(value_1513)
                                                value_1514 = _Cell(value_1513)
                                                _stmt_stack[-1].append(value_1514)
                                                value_1515 = " kartotinis."
                                                value_1516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1515,))
                                                _stmt_stack[-1].append(value_1516)
                                                value_1517 = _Cell(value_1516)
                                                _stmt_stack[-1].append(value_1517)
                                                value_1518 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1514, value_1517)
                                                _stmt_stack[-1].append(value_1518)
                                                value_1519 = _Cell(value_1518)
                                                _stmt_stack[-1].append(value_1519)
                                                value_1520 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1507, value_1519)
                                                _stmt_stack[-1].append(value_1520)
                                                raise _Return(value_1520)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1504()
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
                                    value_1521 = local_t2p_l66_5e235f308e_12
                                    value_1522 = value_1521 <= 6
                                    if value_1522:
                                        def value_1523():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            with _roots.heap.statement_context:
                                                value_1524 = "Neatpažint"
                                                value_1525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1524,))
                                                _stmt_stack[-1].append(value_1525)
                                                value_1526 = _Cell(value_1525)
                                                _stmt_stack[-1].append(value_1526)
                                                value_1527 = local_t2p_l64_adcd6ff785_6.get()
                                                _stmt_stack[-1].append(value_1527)
                                                value_1528 = _Cell(value_1527)
                                                _stmt_stack[-1].append(value_1528)
                                                value_1529 = _Cell("keys")
                                                _stmt_stack[-1].append(value_1529)
                                                value_1530 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1528, value_1529)
                                                _stmt_stack[-1].append(value_1530)
                                                value_1531 = _Cell(value_1530)
                                                _stmt_stack[-1].append(value_1531)
                                                value_1532 = _Cell("length")
                                                _stmt_stack[-1].append(value_1532)
                                                value_1533 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1531, value_1532)
                                                _stmt_stack[-1].append(value_1533)
                                                value_1534 = _Cell(value_1533)
                                                _stmt_stack[-1].append(value_1534)
                                                value_1535 = 1.0
                                                value_1536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1535,))
                                                _stmt_stack[-1].append(value_1536)
                                                value_1537 = _Cell(value_1536)
                                                _stmt_stack[-1].append(value_1537)
                                                value_1538 = _Cell("Gt")
                                                _stmt_stack[-1].append(value_1538)
                                                value_1539 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1534, value_1537, value_1538)
                                                value_1540 = value_1539
                                                value_1541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1540,))
                                                _stmt_stack[-1].append(value_1541)
                                                value_1542 = _Cell(value_1541)
                                                _stmt_stack[-1].append(value_1542)
                                                value_1543 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1542)
                                                if value_1543:
                                                    value_1545 = "i"
                                                    value_1546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1545,))
                                                    _stmt_stack[-1].append(value_1546)
                                                    value_1544 = value_1546
                                                else:
                                                    value_1547 = "as"
                                                    value_1548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1547,))
                                                    _stmt_stack[-1].append(value_1548)
                                                    value_1544 = value_1548
                                                value_1549 = _Cell(value_1544)
                                                _stmt_stack[-1].append(value_1549)
                                                value_1550 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1549)
                                                _stmt_stack[-1].append(value_1550)
                                                value_1551 = _Cell(value_1550)
                                                _stmt_stack[-1].append(value_1551)
                                                value_1552 = " rakt"
                                                value_1553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1552,))
                                                _stmt_stack[-1].append(value_1553)
                                                value_1554 = _Cell(value_1553)
                                                _stmt_stack[-1].append(value_1554)
                                                value_1555 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1551, value_1554)
                                                _stmt_stack[-1].append(value_1555)
                                                value_1556 = _Cell(value_1555)
                                                _stmt_stack[-1].append(value_1556)
                                                value_1557 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1526, value_1556)
                                                _stmt_stack[-1].append(value_1557)
                                                value_1558 = _Cell(value_1557)
                                                _stmt_stack[-1].append(value_1558)
                                                value_1559 = local_t2p_l64_adcd6ff785_6.get()
                                                _stmt_stack[-1].append(value_1559)
                                                value_1560 = _Cell(value_1559)
                                                _stmt_stack[-1].append(value_1560)
                                                value_1561 = _Cell("keys")
                                                _stmt_stack[-1].append(value_1561)
                                                value_1562 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1560, value_1561)
                                                _stmt_stack[-1].append(value_1562)
                                                value_1563 = _Cell(value_1562)
                                                _stmt_stack[-1].append(value_1563)
                                                value_1564 = _Cell("length")
                                                _stmt_stack[-1].append(value_1564)
                                                value_1565 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1563, value_1564)
                                                _stmt_stack[-1].append(value_1565)
                                                value_1566 = _Cell(value_1565)
                                                _stmt_stack[-1].append(value_1566)
                                                value_1567 = 1.0
                                                value_1568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1567,))
                                                _stmt_stack[-1].append(value_1568)
                                                value_1569 = _Cell(value_1568)
                                                _stmt_stack[-1].append(value_1569)
                                                value_1570 = _Cell("Gt")
                                                _stmt_stack[-1].append(value_1570)
                                                value_1571 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1566, value_1569, value_1570)
                                                value_1572 = value_1571
                                                value_1573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1572,))
                                                _stmt_stack[-1].append(value_1573)
                                                value_1574 = _Cell(value_1573)
                                                _stmt_stack[-1].append(value_1574)
                                                value_1575 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1574)
                                                if value_1575:
                                                    value_1577 = "ai"
                                                    value_1578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1577,))
                                                    _stmt_stack[-1].append(value_1578)
                                                    value_1576 = value_1578
                                                else:
                                                    value_1579 = "as"
                                                    value_1580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1579,))
                                                    _stmt_stack[-1].append(value_1580)
                                                    value_1576 = value_1580
                                                value_1581 = _Cell(value_1576)
                                                _stmt_stack[-1].append(value_1581)
                                                value_1582 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1581)
                                                _stmt_stack[-1].append(value_1582)
                                                value_1583 = _Cell(value_1582)
                                                _stmt_stack[-1].append(value_1583)
                                                value_1584 = ": "
                                                value_1585 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1584,))
                                                _stmt_stack[-1].append(value_1585)
                                                value_1586 = _Cell(value_1585)
                                                _stmt_stack[-1].append(value_1586)
                                                value_1587 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1583, value_1586)
                                                _stmt_stack[-1].append(value_1587)
                                                value_1588 = _Cell(value_1587)
                                                _stmt_stack[-1].append(value_1588)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1589 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_1589)
                                                        value_1590 = _Cell(value_1589)
                                                        _stmt_stack[-1].append(value_1590)
                                                        value_1591 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1590)
                                                        _stmt_stack[-1].append(value_1591)
                                                        local_t2p_l136_ae846fa7aa_1591 = value_1591
                                                        _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_1591)
                                                    with _roots.heap.statement_context:
                                                        value_1593 = local_t2p_l136_ae846fa7aa_1591
                                                        value_1594 = _Cell(value_1593)
                                                        _stmt_stack[-1].append(value_1594)
                                                        value_1595 = "joinValues"
                                                        value_1596 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1595,))
                                                        _stmt_stack[-1].append(value_1596)
                                                        value_1597 = _Cell(value_1596)
                                                        _stmt_stack[-1].append(value_1597)
                                                        value_1598 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1594, value_1597)
                                                        _stmt_stack[-1].append(value_1598)
                                                        local_t2p_l137_81d478ef98_1598 = value_1598
                                                        _roots.scopes[-1].append(local_t2p_l137_81d478ef98_1598)
                                                    with _roots.heap.statement_context:
                                                        value_1600 = local_t2p_l136_ae846fa7aa_1591
                                                        value_1601 = _Cell(value_1600)
                                                        _stmt_stack[-1].append(value_1601)
                                                        value_1602 = local_t2p_l137_81d478ef98_1598
                                                        value_1603 = _Cell(value_1602)
                                                        _stmt_stack[-1].append(value_1603)
                                                        value_1604 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1601, value_1603)
                                                        _stmt_stack[-1].append(value_1604)
                                                        local_t2p_l138_ca7e7b6362_1604 = value_1604
                                                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_1604)
                                                    value_1606 = local_t2p_l138_ca7e7b6362_1604
                                                    value_1607 = _Cell(value_1606)
                                                    _stmt_stack[-1].append(value_1607)
                                                    value_1608 = local_t2p_l136_ae846fa7aa_1591
                                                    value_1609 = _Cell(value_1608)
                                                    _stmt_stack[-1].append(value_1609)
                                                    value_1610 = local_t2p_l137_81d478ef98_1598
                                                    value_1611 = _Cell(value_1610)
                                                    _stmt_stack[-1].append(value_1611)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1612 = local_t2p_l64_adcd6ff785_6.get()
                                                            _stmt_stack[-1].append(value_1612)
                                                            value_1613 = _Cell(value_1612)
                                                            _stmt_stack[-1].append(value_1613)
                                                            value_1614 = _Cell("keys")
                                                            _stmt_stack[-1].append(value_1614)
                                                            value_1615 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1613, value_1614)
                                                            _stmt_stack[-1].append(value_1615)
                                                            value_1616 = _Cell(value_1615)
                                                            _stmt_stack[-1].append(value_1616)
                                                            value_1617 = ", "
                                                            value_1618 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1617,))
                                                            _stmt_stack[-1].append(value_1618)
                                                            value_1619 = _Cell(value_1618)
                                                            _stmt_stack[-1].append(value_1619)
                                                            value_1620 = _roots.keep(_Vector([value_1616, value_1619], 2))
                                                            local_t2p_l139_5521bc3a57_1620 = _roots.bind(_Cell(value_1620))
                                                        value_1622 = _roots.keep(local_t2p_l139_5521bc3a57_1620)
                                                        value_1623 = value_1622
                                                    value_1624 = _Cell(value_1623)
                                                    _stmt_stack[-1].append(value_1624)
                                                    value_1625 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1607, value_1609, value_1611, value_1624)
                                                    _stmt_stack[-1].append(value_1625)
                                                    value_1626 = value_1625
                                                value_1627 = _Cell(value_1626)
                                                _stmt_stack[-1].append(value_1627)
                                                value_1628 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1627)
                                                _stmt_stack[-1].append(value_1628)
                                                value_1629 = _Cell(value_1628)
                                                _stmt_stack[-1].append(value_1629)
                                                value_1630 = ""
                                                value_1631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1630,))
                                                _stmt_stack[-1].append(value_1631)
                                                value_1632 = _Cell(value_1631)
                                                _stmt_stack[-1].append(value_1632)
                                                value_1633 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1629, value_1632)
                                                _stmt_stack[-1].append(value_1633)
                                                value_1634 = _Cell(value_1633)
                                                _stmt_stack[-1].append(value_1634)
                                                value_1635 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1588, value_1634)
                                                _stmt_stack[-1].append(value_1635)
                                                value_1636 = _Cell(value_1635)
                                                _stmt_stack[-1].append(value_1636)
                                                value_1637 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1558, value_1636)
                                                _stmt_stack[-1].append(value_1637)
                                                raise _Return(value_1637)
                                        value_1523()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1638 = local_t2p_l66_5e235f308e_12
                                    value_1639 = value_1638 <= 7
                                    if value_1639:
                                        def value_1640():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1641 = "Rastas klaidingas raktas"
                                                value_1642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1641,))
                                                _stmt_stack[-1].append(value_1642)
                                                raise _Return(value_1642)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1640()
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
                                    value_1643 = local_t2p_l66_5e235f308e_12
                                    value_1644 = value_1643 <= 8
                                    if value_1644:
                                        def value_1645():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1646 = "Klaidinga įvestis"
                                                value_1647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1646,))
                                                _stmt_stack[-1].append(value_1647)
                                                raise _Return(value_1647)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1645()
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
                                    value_1648 = local_t2p_l66_5e235f308e_12
                                    value_1649 = value_1648 <= 9
                                    if value_1649:
                                        def value_1650():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1651 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1651)
                                                        value_1652 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1652)
                                                        value_1653 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1651, value_1652)
                                                        _stmt_stack[-1].append(value_1653)
                                                        local_t2p_l140_e536a2cffc_1653 = value_1653
                                                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_1653)
                                                    with _roots.heap.statement_context:
                                                        value_1655 = local_t2p_l140_e536a2cffc_1653
                                                        value_1656 = _Cell(value_1655)
                                                        _stmt_stack[-1].append(value_1656)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1657 = local_t2p_l60_9f8a8b22eb_2.get()
                                                                _stmt_stack[-1].append(value_1657)
                                                                value_1658 = _Cell(value_1657)
                                                                _stmt_stack[-1].append(value_1658)
                                                                value_1659 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1658)
                                                                _stmt_stack[-1].append(value_1659)
                                                                value_1660 = _Cell(value_1659)
                                                                _stmt_stack[-1].append(value_1660)
                                                                value_1661 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_1661)
                                                                value_1662 = _Cell(value_1661)
                                                                _stmt_stack[-1].append(value_1662)
                                                                value_1663 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_1663)
                                                                value_1664 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1662, value_1663)
                                                                _stmt_stack[-1].append(value_1664)
                                                                value_1665 = _Cell(value_1664)
                                                                _stmt_stack[-1].append(value_1665)
                                                                value_1666 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1660, value_1665)
                                                                _stmt_stack[-1].append(value_1666)
                                                                local_t2p_l141_870182163f_1666 = value_1666
                                                                _roots.scopes[-1].append(local_t2p_l141_870182163f_1666)
                                                            value_1668 = local_t2p_l141_870182163f_1666
                                                            value_1669 = value_1668.tag
                                                            value_1670 = value_1669 == 0
                                                            value_1671 = value_1670
                                                            if not value_1670:
                                                                value_1672 = local_t2p_l141_870182163f_1666
                                                                value_1673 = value_1672.tag
                                                                value_1674 = value_1673 == 1
                                                                value_1671 = value_1674
                                                            if value_1671:
                                                                value_1676 = local_t2p_l64_adcd6ff785_6.get()
                                                                _stmt_stack[-1].append(value_1676)
                                                                value_1677 = _Cell(value_1676)
                                                                _stmt_stack[-1].append(value_1677)
                                                                value_1678 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_1678)
                                                                value_1679 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1677, value_1678)
                                                                _stmt_stack[-1].append(value_1679)
                                                                value_1675 = value_1679
                                                            else:
                                                                value_1680 = local_t2p_l141_870182163f_1666
                                                                value_1675 = value_1680
                                                            value_1681 = _roots.keep(value_1675)
                                                        value_1682 = _Cell(value_1681)
                                                        _stmt_stack[-1].append(value_1682)
                                                        value_1683 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1656, value_1682)
                                                    with _roots.heap.statement_context:
                                                        value_1684 = ""
                                                        value_1685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1684,))
                                                        _stmt_stack[-1].append(value_1685)
                                                        value_1686 = _Cell(value_1685)
                                                        _stmt_stack[-1].append(value_1686)
                                                        value_1687 = state.global____npm_cache_packages_e149b34141797f1bdf_80ceb27e2d.get()
                                                        _stmt_stack[-1].append(value_1687)
                                                        value_1688 = _Cell(value_1687)
                                                        _stmt_stack[-1].append(value_1688)
                                                        value_1689 = _Cell("capitalizeFirstCharacter")
                                                        _stmt_stack[-1].append(value_1689)
                                                        value_1690 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1688, value_1689)
                                                        _stmt_stack[-1].append(value_1690)
                                                        value_1691 = _Cell(value_1690)
                                                        _stmt_stack[-1].append(value_1691)
                                                        value_1692 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1692)
                                                        value_1693 = _Cell(value_1692)
                                                        _stmt_stack[-1].append(value_1693)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1694 = local_t2p_l140_e536a2cffc_1653
                                                                        value_1695 = _Cell(value_1694)
                                                                        _stmt_stack[-1].append(value_1695)
                                                                        value_1696 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1695)
                                                                        _stmt_stack[-1].append(value_1696)
                                                                        local_t2p_l142_7614050236_1696 = _roots.bind(_Cell(value_1696))
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_1698 = True
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            if not value_1698:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1699 = local_t2p_l142_7614050236_1696.get()
                                                                                    _stmt_stack[-1].append(value_1699)
                                                                                    value_1700 = value_1699.tag
                                                                                    value_1701 = value_1700 == 0
                                                                                    value_1702 = value_1701
                                                                                    if not value_1701:
                                                                                        value_1703 = local_t2p_l142_7614050236_1696.get()
                                                                                        _stmt_stack[-1].append(value_1703)
                                                                                        value_1704 = value_1703.tag
                                                                                        value_1705 = value_1704 == 1
                                                                                        value_1702 = value_1705
                                                                                    if value_1702:
                                                                                        def value_1706():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1707 = local_t2p_l64_adcd6ff785_6.get()
                                                                                                _stmt_stack[-1].append(value_1707)
                                                                                                value_1708 = _Cell(value_1707)
                                                                                                _stmt_stack[-1].append(value_1708)
                                                                                                value_1709 = _Cell("origin")
                                                                                                _stmt_stack[-1].append(value_1709)
                                                                                                value_1710 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1708, value_1709)
                                                                                                _stmt_stack[-1].append(value_1710)
                                                                                                local_t2p_l142_7614050236_1696.value = value_1710
                                                                                        value_1706()
                                                                                    else:
                                                                                        def value_1711():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Break()
                                                                                        value_1711()
                                                                                with _roots.heap.statement_context:
                                                                                    value_1712 = local_t2p_l142_7614050236_1696.get()
                                                                                    _stmt_stack[-1].append(value_1712)
                                                                                    value_1713 = value_1712.tag
                                                                                    value_1714 = value_1713 == 0
                                                                                    value_1715 = value_1714
                                                                                    if not value_1714:
                                                                                        value_1716 = local_t2p_l142_7614050236_1696.get()
                                                                                        _stmt_stack[-1].append(value_1716)
                                                                                        value_1717 = value_1716.tag
                                                                                        value_1718 = value_1717 == 1
                                                                                        value_1715 = value_1718
                                                                                    if value_1715:
                                                                                        def value_1719():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            try:
                                                                                                value_1720 = "reikšmė"
                                                                                                value_1721 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1720,))
                                                                                                local_t2p_l142_7614050236_1696.value = value_1721
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_1719()
                                                                                    else:
                                                                                        def value_1722():
                                                                                            nonlocal local_t2p_l66_5e235f308e_12
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Break()
                                                                                        value_1722()
                                                                                with _roots.heap.statement_context:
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
                                                                    value_1723 = local_t2p_l142_7614050236_1696.get()
                                                                    _stmt_stack[-1].append(value_1723)
                                                                    value_1724 = value_1723
                                                                value_1725 = _Cell(value_1724)
                                                                _stmt_stack[-1].append(value_1725)
                                                                value_1726 = _roots.keep(_Vector([value_1725], 1))
                                                                local_t2p_l143_6d81c35155_1726 = _roots.bind(_Cell(value_1726))
                                                            value_1728 = _roots.keep(local_t2p_l143_6d81c35155_1726)
                                                            value_1729 = value_1728
                                                        value_1730 = _Cell(value_1729)
                                                        _stmt_stack[-1].append(value_1730)
                                                        value_1731 = _Cell("capitalizeFirstCharacter")
                                                        _stmt_stack[-1].append(value_1731)
                                                        value_1732 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1732)
                                                        value_1733 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1691, value_1693, value_1730, value_1731, value_1732)
                                                        _stmt_stack[-1].append(value_1733)
                                                        value_1734 = _Cell(value_1733)
                                                        _stmt_stack[-1].append(value_1734)
                                                        value_1735 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1734)
                                                        _stmt_stack[-1].append(value_1735)
                                                        value_1736 = _Cell(value_1735)
                                                        _stmt_stack[-1].append(value_1736)
                                                        value_1737 = " turi klaidingą įvestį"
                                                        value_1738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1737,))
                                                        _stmt_stack[-1].append(value_1738)
                                                        value_1739 = _Cell(value_1738)
                                                        _stmt_stack[-1].append(value_1739)
                                                        value_1740 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1736, value_1739)
                                                        _stmt_stack[-1].append(value_1740)
                                                        value_1741 = _Cell(value_1740)
                                                        _stmt_stack[-1].append(value_1741)
                                                        value_1742 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1686, value_1741)
                                                        _stmt_stack[-1].append(value_1742)
                                                        raise _Return(value_1742)
                                        value_1650()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1743 = local_t2p_l66_5e235f308e_12
                                    value_1744 = value_1743 <= 10
                                    if value_1744:
                                        def value_1745():
                                            nonlocal local_t2p_l66_5e235f308e_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1746 = "Klaidinga įvestis"
                                                value_1747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1746,))
                                                _stmt_stack[-1].append(value_1747)
                                                raise _Return(value_1747)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1745()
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
                                if value_15.type_key == "_exception_25d6fec4f187a6":
                                    with _roots.heap.scope_context:
                                        local_t2p_l144_afba9a0f90_1747 = _roots.bind(_Cell(value_15.value))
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
                value_1749 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1749)
                raise _Return(value_1749)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ac4f82ef0a = False
def fn____npm_cache_packages_e149b34141797f1bdf_ac4f82ef0a(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4, local_t2p_l150_e87f8ce08f_5, local_t2p_l151_9fc4f6207a_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ac4f82ef0a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac4f82ef0a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac4f82ef0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac4f82ef0a = True
    with state._heap.frame(state, (local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4, local_t2p_l150_e87f8ce08f_5, local_t2p_l151_9fc4f6207a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l145_0cd52f4c23_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l146_e0c98ecf34_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l147_f90dc91665_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l151_9fc4f6207a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l148_6d4368a803_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l149_a3697c3e83_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l151_9fc4f6207a_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn____npm_cache_packages_e149b34141797f1bdf_77b3b049a6(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d3ce02b982 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d3ce02b982(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d3ce02b982"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3ce02b982, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3ce02b982:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3ce02b982 = True
    with state._heap.frame(state, (local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2,)) as _roots:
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
                local_t2p_l155_a896252f35_6 = value_6
                _roots.scopes[-1].append(local_t2p_l155_a896252f35_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l155_a896252f35_6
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
                local_t2p_l156_cfe87aebb9_15 = value_15
                _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l157_50fb04dc1b_19 = value_19
                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l158_d72a5b5a82_23 = value_23
                _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l155_a896252f35_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("getSizing")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(4.0)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("function getSizing(origin, unitType, inclusive, targetShouldBe) {\n        const result = Sizable[origin] ?? null;\n        if (result === null)\n            return result;\n        return {\n            unit: result.unit[unitType],\n            verb: result.verb[targetShouldBe][inclusive ? \"inclusive\" : \"notInclusive\"],\n        };\n    }")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l156_cfe87aebb9_15
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_d6e8629d71(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d6e8629d71, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d6e8629d71), (state, capture0,))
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
                value_42 = local_t2p_l156_cfe87aebb9_15
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l159_6525af1b89_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l159_6525af1b89_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l159_6525af1b89_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("string")
                        _stmt_stack[-1].append(value_48)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l160_dba3228c45_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l160_dba3228c45_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l160_dba3228c45_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("unit")
                                _stmt_stack[-1].append(value_53)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_54)
                                        local_t2p_l161_56399994a4_54 = value_54
                                        _roots.scopes[-1].append(local_t2p_l161_56399994a4_54)
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l161_56399994a4_54
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell("one")
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = "simbolis"
                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_57, value_58, value_61)
                                    with _roots.heap.statement_context:
                                        value_63 = local_t2p_l161_56399994a4_54
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell("few")
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = "simboliai"
                                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_64, value_65, value_68)
                                    with _roots.heap.statement_context:
                                        value_70 = local_t2p_l161_56399994a4_54
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell("many")
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = "simbolių"
                                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_71, value_72, value_75)
                                    value_77 = local_t2p_l161_56399994a4_54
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
                                value_81 = local_t2p_l160_dba3228c45_49
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell("verb")
                                _stmt_stack[-1].append(value_83)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_84 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_84)
                                        local_t2p_l162_8080691cd2_84 = value_84
                                        _roots.scopes[-1].append(local_t2p_l162_8080691cd2_84)
                                    with _roots.heap.statement_context:
                                        value_86 = local_t2p_l162_8080691cd2_84
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _Cell("smaller")
                                        _stmt_stack[-1].append(value_88)
                                        def value_89():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_90 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_90)
                                                    local_t2p_l163_2b47db7f96_90 = value_90
                                                    _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_90)
                                                with _roots.heap.statement_context:
                                                    value_92 = local_t2p_l163_2b47db7f96_90
                                                    value_93 = _Cell(value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = _Cell("inclusive")
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = "turi būti ne ilgesnė kaip"
                                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = _Cell(value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_93, value_94, value_97)
                                                with _roots.heap.statement_context:
                                                    value_99 = local_t2p_l163_2b47db7f96_90
                                                    value_100 = _Cell(value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = _Cell("notInclusive")
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = "turi būti trumpesnė kaip"
                                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_100, value_101, value_104)
                                                value_106 = local_t2p_l163_2b47db7f96_90
                                                value_107 = value_106
                                            return value_107
                                        value_108 = _roots.keep(value_89())
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_87, value_88, value_109)
                                    with _roots.heap.statement_context:
                                        value_111 = local_t2p_l162_8080691cd2_84
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _Cell("bigger")
                                        _stmt_stack[-1].append(value_113)
                                        def value_114():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_115 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_115)
                                                    local_t2p_l164_eedf7b2887_115 = value_115
                                                    _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_115)
                                                with _roots.heap.statement_context:
                                                    value_117 = local_t2p_l164_eedf7b2887_115
                                                    value_118 = _Cell(value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell("inclusive")
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = "turi būti ne trumpesnė kaip"
                                                    value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = _Cell(value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_118, value_119, value_122)
                                                with _roots.heap.statement_context:
                                                    value_124 = local_t2p_l164_eedf7b2887_115
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _Cell("notInclusive")
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = "turi būti ilgesnė kaip"
                                                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = _Cell(value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_129)
                                                value_131 = local_t2p_l164_eedf7b2887_115
                                                value_132 = value_131
                                            return value_132
                                        value_133 = _roots.keep(value_114())
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_112, value_113, value_134)
                                    value_136 = local_t2p_l162_8080691cd2_84
                                    value_137 = value_136
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_82, value_83, value_138)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_140 = local_t2p_l160_dba3228c45_49
                            value_141 = value_140
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_47, value_48, value_142)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_144 = local_t2p_l159_6525af1b89_44
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell("file")
                        _stmt_stack[-1].append(value_146)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_147 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_147)
                                local_t2p_l165_e9f40e69ab_147 = value_147
                                _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_147)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_149 = local_t2p_l165_e9f40e69ab_147
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell("unit")
                                _stmt_stack[-1].append(value_151)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_152)
                                        local_t2p_l166_17780fbaaa_152 = value_152
                                        _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_152)
                                    with _roots.heap.statement_context:
                                        value_154 = local_t2p_l166_17780fbaaa_152
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = _Cell("one")
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = "baitas"
                                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_155, value_156, value_159)
                                    with _roots.heap.statement_context:
                                        value_161 = local_t2p_l166_17780fbaaa_152
                                        value_162 = _Cell(value_161)
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = _Cell("few")
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = "baitai"
                                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_162, value_163, value_166)
                                    with _roots.heap.statement_context:
                                        value_168 = local_t2p_l166_17780fbaaa_152
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = _Cell("many")
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = "baitų"
                                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_169, value_170, value_173)
                                    value_175 = local_t2p_l166_17780fbaaa_152
                                    value_176 = value_175
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_150, value_151, value_177)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_179 = local_t2p_l165_e9f40e69ab_147
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell("verb")
                                _stmt_stack[-1].append(value_181)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_182 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_182)
                                        local_t2p_l167_539316a31d_182 = value_182
                                        _roots.scopes[-1].append(local_t2p_l167_539316a31d_182)
                                    with _roots.heap.statement_context:
                                        value_184 = local_t2p_l167_539316a31d_182
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = _Cell("smaller")
                                        _stmt_stack[-1].append(value_186)
                                        def value_187():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_188 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_188)
                                                    local_t2p_l168_b0cb593167_188 = value_188
                                                    _roots.scopes[-1].append(local_t2p_l168_b0cb593167_188)
                                                with _roots.heap.statement_context:
                                                    value_190 = local_t2p_l168_b0cb593167_188
                                                    value_191 = _Cell(value_190)
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = _Cell("inclusive")
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = "turi būti ne didesnis kaip"
                                                    value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_191, value_192, value_195)
                                                with _roots.heap.statement_context:
                                                    value_197 = local_t2p_l168_b0cb593167_188
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = _Cell("notInclusive")
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = "turi būti mažesnis kaip"
                                                    value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = _Cell(value_201)
                                                    _stmt_stack[-1].append(value_202)
                                                    value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_198, value_199, value_202)
                                                value_204 = local_t2p_l168_b0cb593167_188
                                                value_205 = value_204
                                            return value_205
                                        value_206 = _roots.keep(value_187())
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_185, value_186, value_207)
                                    with _roots.heap.statement_context:
                                        value_209 = local_t2p_l167_539316a31d_182
                                        value_210 = _Cell(value_209)
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = _Cell("bigger")
                                        _stmt_stack[-1].append(value_211)
                                        def value_212():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_213 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_213)
                                                    local_t2p_l169_cfb1510321_213 = value_213
                                                    _roots.scopes[-1].append(local_t2p_l169_cfb1510321_213)
                                                with _roots.heap.statement_context:
                                                    value_215 = local_t2p_l169_cfb1510321_213
                                                    value_216 = _Cell(value_215)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = _Cell("inclusive")
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = "turi būti ne mažesnis kaip"
                                                    value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = _Cell(value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_216, value_217, value_220)
                                                with _roots.heap.statement_context:
                                                    value_222 = local_t2p_l169_cfb1510321_213
                                                    value_223 = _Cell(value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = _Cell("notInclusive")
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = "turi būti didesnis kaip"
                                                    value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = _Cell(value_226)
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_223, value_224, value_227)
                                                value_229 = local_t2p_l169_cfb1510321_213
                                                value_230 = value_229
                                            return value_230
                                        value_231 = _roots.keep(value_212())
                                        value_232 = _Cell(value_231)
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_210, value_211, value_232)
                                    value_234 = local_t2p_l167_539316a31d_182
                                    value_235 = value_234
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_180, value_181, value_236)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = local_t2p_l165_e9f40e69ab_147
                            value_239 = value_238
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_145, value_146, value_240)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_242 = local_t2p_l159_6525af1b89_44
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("array")
                        _stmt_stack[-1].append(value_244)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_245 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_245)
                                local_t2p_l170_ee05324780_245 = value_245
                                _roots.scopes[-1].append(local_t2p_l170_ee05324780_245)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_247 = local_t2p_l170_ee05324780_245
                                value_248 = _Cell(value_247)
                                _stmt_stack[-1].append(value_248)
                                value_249 = _Cell("unit")
                                _stmt_stack[-1].append(value_249)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_250 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_250)
                                        local_t2p_l171_a234491217_250 = value_250
                                        _roots.scopes[-1].append(local_t2p_l171_a234491217_250)
                                    with _roots.heap.statement_context:
                                        value_252 = local_t2p_l171_a234491217_250
                                        value_253 = _Cell(value_252)
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = _Cell("one")
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = "elementą"
                                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_253, value_254, value_257)
                                    with _roots.heap.statement_context:
                                        value_259 = local_t2p_l171_a234491217_250
                                        value_260 = _Cell(value_259)
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = _Cell("few")
                                        _stmt_stack[-1].append(value_261)
                                        value_262 = "elementus"
                                        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = _Cell(value_263)
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_260, value_261, value_264)
                                    with _roots.heap.statement_context:
                                        value_266 = local_t2p_l171_a234491217_250
                                        value_267 = _Cell(value_266)
                                        _stmt_stack[-1].append(value_267)
                                        value_268 = _Cell("many")
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = "elementų"
                                        value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = _Cell(value_270)
                                        _stmt_stack[-1].append(value_271)
                                        value_272 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_267, value_268, value_271)
                                    value_273 = local_t2p_l171_a234491217_250
                                    value_274 = value_273
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_248, value_249, value_275)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_277 = local_t2p_l170_ee05324780_245
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = _Cell("verb")
                                _stmt_stack[-1].append(value_279)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_280 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_280)
                                        local_t2p_l172_329f1406cf_280 = value_280
                                        _roots.scopes[-1].append(local_t2p_l172_329f1406cf_280)
                                    with _roots.heap.statement_context:
                                        value_282 = local_t2p_l172_329f1406cf_280
                                        value_283 = _Cell(value_282)
                                        _stmt_stack[-1].append(value_283)
                                        value_284 = _Cell("smaller")
                                        _stmt_stack[-1].append(value_284)
                                        def value_285():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_286 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_286)
                                                    local_t2p_l173_06567c6827_286 = value_286
                                                    _roots.scopes[-1].append(local_t2p_l173_06567c6827_286)
                                                with _roots.heap.statement_context:
                                                    value_288 = local_t2p_l173_06567c6827_286
                                                    value_289 = _Cell(value_288)
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = _Cell("inclusive")
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = "turi turėti ne daugiau kaip"
                                                    value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_291,))
                                                    _stmt_stack[-1].append(value_292)
                                                    value_293 = _Cell(value_292)
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_289, value_290, value_293)
                                                with _roots.heap.statement_context:
                                                    value_295 = local_t2p_l173_06567c6827_286
                                                    value_296 = _Cell(value_295)
                                                    _stmt_stack[-1].append(value_296)
                                                    value_297 = _Cell("notInclusive")
                                                    _stmt_stack[-1].append(value_297)
                                                    value_298 = "turi turėti mažiau kaip"
                                                    value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = _Cell(value_299)
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_296, value_297, value_300)
                                                value_302 = local_t2p_l173_06567c6827_286
                                                value_303 = value_302
                                            return value_303
                                        value_304 = _roots.keep(value_285())
                                        value_305 = _Cell(value_304)
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_283, value_284, value_305)
                                    with _roots.heap.statement_context:
                                        value_307 = local_t2p_l172_329f1406cf_280
                                        value_308 = _Cell(value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = _Cell("bigger")
                                        _stmt_stack[-1].append(value_309)
                                        def value_310():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_311 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_311)
                                                    local_t2p_l174_40543aba3e_311 = value_311
                                                    _roots.scopes[-1].append(local_t2p_l174_40543aba3e_311)
                                                with _roots.heap.statement_context:
                                                    value_313 = local_t2p_l174_40543aba3e_311
                                                    value_314 = _Cell(value_313)
                                                    _stmt_stack[-1].append(value_314)
                                                    value_315 = _Cell("inclusive")
                                                    _stmt_stack[-1].append(value_315)
                                                    value_316 = "turi turėti ne mažiau kaip"
                                                    value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
                                                    _stmt_stack[-1].append(value_317)
                                                    value_318 = _Cell(value_317)
                                                    _stmt_stack[-1].append(value_318)
                                                    value_319 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_314, value_315, value_318)
                                                with _roots.heap.statement_context:
                                                    value_320 = local_t2p_l174_40543aba3e_311
                                                    value_321 = _Cell(value_320)
                                                    _stmt_stack[-1].append(value_321)
                                                    value_322 = _Cell("notInclusive")
                                                    _stmt_stack[-1].append(value_322)
                                                    value_323 = "turi turėti daugiau kaip"
                                                    value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                                                    _stmt_stack[-1].append(value_324)
                                                    value_325 = _Cell(value_324)
                                                    _stmt_stack[-1].append(value_325)
                                                    value_326 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_321, value_322, value_325)
                                                value_327 = local_t2p_l174_40543aba3e_311
                                                value_328 = value_327
                                            return value_328
                                        value_329 = _roots.keep(value_310())
                                        value_330 = _Cell(value_329)
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_308, value_309, value_330)
                                    value_332 = local_t2p_l172_329f1406cf_280
                                    value_333 = value_332
                                value_334 = _Cell(value_333)
                                _stmt_stack[-1].append(value_334)
                                value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_278, value_279, value_334)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_336 = local_t2p_l170_ee05324780_245
                            value_337 = value_336
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_243, value_244, value_338)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_340 = local_t2p_l159_6525af1b89_44
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell("set")
                        _stmt_stack[-1].append(value_342)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_343 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_343)
                                local_t2p_l175_9a4619eb6b_343 = value_343
                                _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_343)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_345 = local_t2p_l175_9a4619eb6b_343
                                value_346 = _Cell(value_345)
                                _stmt_stack[-1].append(value_346)
                                value_347 = _Cell("unit")
                                _stmt_stack[-1].append(value_347)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_348 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_348)
                                        local_t2p_l176_e12fe5541c_348 = value_348
                                        _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_348)
                                    with _roots.heap.statement_context:
                                        value_350 = local_t2p_l176_e12fe5541c_348
                                        value_351 = _Cell(value_350)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = _Cell("one")
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = "elementą"
                                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_353,))
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = _Cell(value_354)
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_351, value_352, value_355)
                                    with _roots.heap.statement_context:
                                        value_357 = local_t2p_l176_e12fe5541c_348
                                        value_358 = _Cell(value_357)
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = _Cell("few")
                                        _stmt_stack[-1].append(value_359)
                                        value_360 = "elementus"
                                        value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_360,))
                                        _stmt_stack[-1].append(value_361)
                                        value_362 = _Cell(value_361)
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_358, value_359, value_362)
                                    with _roots.heap.statement_context:
                                        value_364 = local_t2p_l176_e12fe5541c_348
                                        value_365 = _Cell(value_364)
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = _Cell("many")
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = "elementų"
                                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                                        _stmt_stack[-1].append(value_368)
                                        value_369 = _Cell(value_368)
                                        _stmt_stack[-1].append(value_369)
                                        value_370 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_365, value_366, value_369)
                                    value_371 = local_t2p_l176_e12fe5541c_348
                                    value_372 = value_371
                                value_373 = _Cell(value_372)
                                _stmt_stack[-1].append(value_373)
                                value_374 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_346, value_347, value_373)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_375 = local_t2p_l175_9a4619eb6b_343
                                value_376 = _Cell(value_375)
                                _stmt_stack[-1].append(value_376)
                                value_377 = _Cell("verb")
                                _stmt_stack[-1].append(value_377)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_378 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_378)
                                        local_t2p_l177_6943ff4e80_378 = value_378
                                        _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_378)
                                    with _roots.heap.statement_context:
                                        value_380 = local_t2p_l177_6943ff4e80_378
                                        value_381 = _Cell(value_380)
                                        _stmt_stack[-1].append(value_381)
                                        value_382 = _Cell("smaller")
                                        _stmt_stack[-1].append(value_382)
                                        def value_383():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_384 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_384)
                                                    local_t2p_l178_3fae759af4_384 = value_384
                                                    _roots.scopes[-1].append(local_t2p_l178_3fae759af4_384)
                                                with _roots.heap.statement_context:
                                                    value_386 = local_t2p_l178_3fae759af4_384
                                                    value_387 = _Cell(value_386)
                                                    _stmt_stack[-1].append(value_387)
                                                    value_388 = _Cell("inclusive")
                                                    _stmt_stack[-1].append(value_388)
                                                    value_389 = "turi turėti ne daugiau kaip"
                                                    value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_389,))
                                                    _stmt_stack[-1].append(value_390)
                                                    value_391 = _Cell(value_390)
                                                    _stmt_stack[-1].append(value_391)
                                                    value_392 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_387, value_388, value_391)
                                                with _roots.heap.statement_context:
                                                    value_393 = local_t2p_l178_3fae759af4_384
                                                    value_394 = _Cell(value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = _Cell("notInclusive")
                                                    _stmt_stack[-1].append(value_395)
                                                    value_396 = "turi turėti mažiau kaip"
                                                    value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_396,))
                                                    _stmt_stack[-1].append(value_397)
                                                    value_398 = _Cell(value_397)
                                                    _stmt_stack[-1].append(value_398)
                                                    value_399 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_394, value_395, value_398)
                                                value_400 = local_t2p_l178_3fae759af4_384
                                                value_401 = value_400
                                            return value_401
                                        value_402 = _roots.keep(value_383())
                                        value_403 = _Cell(value_402)
                                        _stmt_stack[-1].append(value_403)
                                        value_404 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_381, value_382, value_403)
                                    with _roots.heap.statement_context:
                                        value_405 = local_t2p_l177_6943ff4e80_378
                                        value_406 = _Cell(value_405)
                                        _stmt_stack[-1].append(value_406)
                                        value_407 = _Cell("bigger")
                                        _stmt_stack[-1].append(value_407)
                                        def value_408():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_409 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_409)
                                                    local_t2p_l179_3f91bb9e57_409 = value_409
                                                    _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_409)
                                                with _roots.heap.statement_context:
                                                    value_411 = local_t2p_l179_3f91bb9e57_409
                                                    value_412 = _Cell(value_411)
                                                    _stmt_stack[-1].append(value_412)
                                                    value_413 = _Cell("inclusive")
                                                    _stmt_stack[-1].append(value_413)
                                                    value_414 = "turi turėti ne mažiau kaip"
                                                    value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_414,))
                                                    _stmt_stack[-1].append(value_415)
                                                    value_416 = _Cell(value_415)
                                                    _stmt_stack[-1].append(value_416)
                                                    value_417 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_412, value_413, value_416)
                                                with _roots.heap.statement_context:
                                                    value_418 = local_t2p_l179_3f91bb9e57_409
                                                    value_419 = _Cell(value_418)
                                                    _stmt_stack[-1].append(value_419)
                                                    value_420 = _Cell("notInclusive")
                                                    _stmt_stack[-1].append(value_420)
                                                    value_421 = "turi turėti daugiau kaip"
                                                    value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_421,))
                                                    _stmt_stack[-1].append(value_422)
                                                    value_423 = _Cell(value_422)
                                                    _stmt_stack[-1].append(value_423)
                                                    value_424 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_419, value_420, value_423)
                                                value_425 = local_t2p_l179_3f91bb9e57_409
                                                value_426 = value_425
                                            return value_426
                                        value_427 = _roots.keep(value_408())
                                        value_428 = _Cell(value_427)
                                        _stmt_stack[-1].append(value_428)
                                        value_429 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_406, value_407, value_428)
                                    value_430 = local_t2p_l177_6943ff4e80_378
                                    value_431 = value_430
                                value_432 = _Cell(value_431)
                                _stmt_stack[-1].append(value_432)
                                value_433 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_376, value_377, value_432)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_434 = local_t2p_l175_9a4619eb6b_343
                            value_435 = value_434
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_341, value_342, value_436)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_438 = local_t2p_l159_6525af1b89_44
                    value_439 = value_438
                value_440 = _Cell(value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_440)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_442 = local_t2p_l157_50fb04dc1b_19
                value_443 = _Cell(value_442)
                _stmt_stack[-1].append(value_443)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_444 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_444)
                        local_t2p_l180_1b5db7117d_444 = value_444
                        _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_444)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_446 = local_t2p_l180_1b5db7117d_444
                        value_447 = _Cell(value_446)
                        _stmt_stack[-1].append(value_447)
                        value_448 = _Cell("regex")
                        _stmt_stack[-1].append(value_448)
                        value_449 = "įvestis"
                        value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_447, value_448, value_451)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_453 = local_t2p_l180_1b5db7117d_444
                        value_454 = _Cell(value_453)
                        _stmt_stack[-1].append(value_454)
                        value_455 = _Cell("email")
                        _stmt_stack[-1].append(value_455)
                        value_456 = "el. pašto adresas"
                        value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_456,))
                        _stmt_stack[-1].append(value_457)
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        value_459 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_454, value_455, value_458)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_460 = local_t2p_l180_1b5db7117d_444
                        value_461 = _Cell(value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell("url")
                        _stmt_stack[-1].append(value_462)
                        value_463 = "URL"
                        value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_463,))
                        _stmt_stack[-1].append(value_464)
                        value_465 = _Cell(value_464)
                        _stmt_stack[-1].append(value_465)
                        value_466 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_461, value_462, value_465)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_467 = local_t2p_l180_1b5db7117d_444
                        value_468 = _Cell(value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = _Cell("emoji")
                        _stmt_stack[-1].append(value_469)
                        value_470 = "jaustukas"
                        value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_470,))
                        _stmt_stack[-1].append(value_471)
                        value_472 = _Cell(value_471)
                        _stmt_stack[-1].append(value_472)
                        value_473 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_468, value_469, value_472)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_474 = local_t2p_l180_1b5db7117d_444
                        value_475 = _Cell(value_474)
                        _stmt_stack[-1].append(value_475)
                        value_476 = _Cell("uuid")
                        _stmt_stack[-1].append(value_476)
                        value_477 = "UUID"
                        value_478 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_477,))
                        _stmt_stack[-1].append(value_478)
                        value_479 = _Cell(value_478)
                        _stmt_stack[-1].append(value_479)
                        value_480 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_475, value_476, value_479)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_481 = local_t2p_l180_1b5db7117d_444
                        value_482 = _Cell(value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell("uuidv4")
                        _stmt_stack[-1].append(value_483)
                        value_484 = "UUIDv4"
                        value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_484,))
                        _stmt_stack[-1].append(value_485)
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        value_487 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_482, value_483, value_486)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_488 = local_t2p_l180_1b5db7117d_444
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = _Cell("uuidv6")
                        _stmt_stack[-1].append(value_490)
                        value_491 = "UUIDv6"
                        value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_491,))
                        _stmt_stack[-1].append(value_492)
                        value_493 = _Cell(value_492)
                        _stmt_stack[-1].append(value_493)
                        value_494 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_489, value_490, value_493)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_495 = local_t2p_l180_1b5db7117d_444
                        value_496 = _Cell(value_495)
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell("nanoid")
                        _stmt_stack[-1].append(value_497)
                        value_498 = "nanoid"
                        value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_498,))
                        _stmt_stack[-1].append(value_499)
                        value_500 = _Cell(value_499)
                        _stmt_stack[-1].append(value_500)
                        value_501 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_496, value_497, value_500)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_502 = local_t2p_l180_1b5db7117d_444
                        value_503 = _Cell(value_502)
                        _stmt_stack[-1].append(value_503)
                        value_504 = _Cell("guid")
                        _stmt_stack[-1].append(value_504)
                        value_505 = "GUID"
                        value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_505,))
                        _stmt_stack[-1].append(value_506)
                        value_507 = _Cell(value_506)
                        _stmt_stack[-1].append(value_507)
                        value_508 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_503, value_504, value_507)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_509 = local_t2p_l180_1b5db7117d_444
                        value_510 = _Cell(value_509)
                        _stmt_stack[-1].append(value_510)
                        value_511 = _Cell("cuid")
                        _stmt_stack[-1].append(value_511)
                        value_512 = "cuid"
                        value_513 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_512,))
                        _stmt_stack[-1].append(value_513)
                        value_514 = _Cell(value_513)
                        _stmt_stack[-1].append(value_514)
                        value_515 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_510, value_511, value_514)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_516 = local_t2p_l180_1b5db7117d_444
                        value_517 = _Cell(value_516)
                        _stmt_stack[-1].append(value_517)
                        value_518 = _Cell("cuid2")
                        _stmt_stack[-1].append(value_518)
                        value_519 = "cuid2"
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
                        value_523 = local_t2p_l180_1b5db7117d_444
                        value_524 = _Cell(value_523)
                        _stmt_stack[-1].append(value_524)
                        value_525 = _Cell("ulid")
                        _stmt_stack[-1].append(value_525)
                        value_526 = "ULID"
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
                        value_530 = local_t2p_l180_1b5db7117d_444
                        value_531 = _Cell(value_530)
                        _stmt_stack[-1].append(value_531)
                        value_532 = _Cell("xid")
                        _stmt_stack[-1].append(value_532)
                        value_533 = "XID"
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
                    _stmt_stack.append([])
                    try:
                        value_537 = local_t2p_l180_1b5db7117d_444
                        value_538 = _Cell(value_537)
                        _stmt_stack[-1].append(value_538)
                        value_539 = _Cell("ksuid")
                        _stmt_stack[-1].append(value_539)
                        value_540 = "KSUID"
                        value_541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_540,))
                        _stmt_stack[-1].append(value_541)
                        value_542 = _Cell(value_541)
                        _stmt_stack[-1].append(value_542)
                        value_543 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_538, value_539, value_542)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_544 = local_t2p_l180_1b5db7117d_444
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        value_546 = _Cell("datetime")
                        _stmt_stack[-1].append(value_546)
                        value_547 = "ISO data ir laikas"
                        value_548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_547,))
                        _stmt_stack[-1].append(value_548)
                        value_549 = _Cell(value_548)
                        _stmt_stack[-1].append(value_549)
                        value_550 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_545, value_546, value_549)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_551 = local_t2p_l180_1b5db7117d_444
                        value_552 = _Cell(value_551)
                        _stmt_stack[-1].append(value_552)
                        value_553 = _Cell("date")
                        _stmt_stack[-1].append(value_553)
                        value_554 = "ISO data"
                        value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_554,))
                        _stmt_stack[-1].append(value_555)
                        value_556 = _Cell(value_555)
                        _stmt_stack[-1].append(value_556)
                        value_557 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_552, value_553, value_556)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_558 = local_t2p_l180_1b5db7117d_444
                        value_559 = _Cell(value_558)
                        _stmt_stack[-1].append(value_559)
                        value_560 = _Cell("time")
                        _stmt_stack[-1].append(value_560)
                        value_561 = "ISO laikas"
                        value_562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_561,))
                        _stmt_stack[-1].append(value_562)
                        value_563 = _Cell(value_562)
                        _stmt_stack[-1].append(value_563)
                        value_564 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_559, value_560, value_563)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_565 = local_t2p_l180_1b5db7117d_444
                        value_566 = _Cell(value_565)
                        _stmt_stack[-1].append(value_566)
                        value_567 = _Cell("duration")
                        _stmt_stack[-1].append(value_567)
                        value_568 = "ISO trukmė"
                        value_569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_568,))
                        _stmt_stack[-1].append(value_569)
                        value_570 = _Cell(value_569)
                        _stmt_stack[-1].append(value_570)
                        value_571 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_566, value_567, value_570)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_572 = local_t2p_l180_1b5db7117d_444
                        value_573 = _Cell(value_572)
                        _stmt_stack[-1].append(value_573)
                        value_574 = _Cell("ipv4")
                        _stmt_stack[-1].append(value_574)
                        value_575 = "IPv4 adresas"
                        value_576 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_575,))
                        _stmt_stack[-1].append(value_576)
                        value_577 = _Cell(value_576)
                        _stmt_stack[-1].append(value_577)
                        value_578 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_573, value_574, value_577)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_579 = local_t2p_l180_1b5db7117d_444
                        value_580 = _Cell(value_579)
                        _stmt_stack[-1].append(value_580)
                        value_581 = _Cell("ipv6")
                        _stmt_stack[-1].append(value_581)
                        value_582 = "IPv6 adresas"
                        value_583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_582,))
                        _stmt_stack[-1].append(value_583)
                        value_584 = _Cell(value_583)
                        _stmt_stack[-1].append(value_584)
                        value_585 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_580, value_581, value_584)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_586 = local_t2p_l180_1b5db7117d_444
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        value_588 = _Cell("mac")
                        _stmt_stack[-1].append(value_588)
                        value_589 = "MAC adresas"
                        value_590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_589,))
                        _stmt_stack[-1].append(value_590)
                        value_591 = _Cell(value_590)
                        _stmt_stack[-1].append(value_591)
                        value_592 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_587, value_588, value_591)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_593 = local_t2p_l180_1b5db7117d_444
                        value_594 = _Cell(value_593)
                        _stmt_stack[-1].append(value_594)
                        value_595 = _Cell("cidrv4")
                        _stmt_stack[-1].append(value_595)
                        value_596 = "IPv4 tinklo prefiksas (CIDR)"
                        value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_596,))
                        _stmt_stack[-1].append(value_597)
                        value_598 = _Cell(value_597)
                        _stmt_stack[-1].append(value_598)
                        value_599 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_594, value_595, value_598)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_600 = local_t2p_l180_1b5db7117d_444
                        value_601 = _Cell(value_600)
                        _stmt_stack[-1].append(value_601)
                        value_602 = _Cell("cidrv6")
                        _stmt_stack[-1].append(value_602)
                        value_603 = "IPv6 tinklo prefiksas (CIDR)"
                        value_604 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_603,))
                        _stmt_stack[-1].append(value_604)
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        value_606 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_601, value_602, value_605)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_607 = local_t2p_l180_1b5db7117d_444
                        value_608 = _Cell(value_607)
                        _stmt_stack[-1].append(value_608)
                        value_609 = _Cell("base64")
                        _stmt_stack[-1].append(value_609)
                        value_610 = "base64 užkoduota eilutė"
                        value_611 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_610,))
                        _stmt_stack[-1].append(value_611)
                        value_612 = _Cell(value_611)
                        _stmt_stack[-1].append(value_612)
                        value_613 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_608, value_609, value_612)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_614 = local_t2p_l180_1b5db7117d_444
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        value_616 = _Cell("base64url")
                        _stmt_stack[-1].append(value_616)
                        value_617 = "base64url užkoduota eilutė"
                        value_618 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_617,))
                        _stmt_stack[-1].append(value_618)
                        value_619 = _Cell(value_618)
                        _stmt_stack[-1].append(value_619)
                        value_620 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_615, value_616, value_619)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_621 = local_t2p_l180_1b5db7117d_444
                        value_622 = _Cell(value_621)
                        _stmt_stack[-1].append(value_622)
                        value_623 = _Cell("json_string")
                        _stmt_stack[-1].append(value_623)
                        value_624 = "JSON eilutė"
                        value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_624,))
                        _stmt_stack[-1].append(value_625)
                        value_626 = _Cell(value_625)
                        _stmt_stack[-1].append(value_626)
                        value_627 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_622, value_623, value_626)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_628 = local_t2p_l180_1b5db7117d_444
                        value_629 = _Cell(value_628)
                        _stmt_stack[-1].append(value_629)
                        value_630 = _Cell("e164")
                        _stmt_stack[-1].append(value_630)
                        value_631 = "E.164 numeris"
                        value_632 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_631,))
                        _stmt_stack[-1].append(value_632)
                        value_633 = _Cell(value_632)
                        _stmt_stack[-1].append(value_633)
                        value_634 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_629, value_630, value_633)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_635 = local_t2p_l180_1b5db7117d_444
                        value_636 = _Cell(value_635)
                        _stmt_stack[-1].append(value_636)
                        value_637 = _Cell("credit_card")
                        _stmt_stack[-1].append(value_637)
                        value_638 = "kredito kortelės numeris"
                        value_639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_638,))
                        _stmt_stack[-1].append(value_639)
                        value_640 = _Cell(value_639)
                        _stmt_stack[-1].append(value_640)
                        value_641 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_636, value_637, value_640)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_642 = local_t2p_l180_1b5db7117d_444
                        value_643 = _Cell(value_642)
                        _stmt_stack[-1].append(value_643)
                        value_644 = _Cell("currency_code")
                        _stmt_stack[-1].append(value_644)
                        value_645 = "valiutos kodas"
                        value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_645,))
                        _stmt_stack[-1].append(value_646)
                        value_647 = _Cell(value_646)
                        _stmt_stack[-1].append(value_647)
                        value_648 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_643, value_644, value_647)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_649 = local_t2p_l180_1b5db7117d_444
                        value_650 = _Cell(value_649)
                        _stmt_stack[-1].append(value_650)
                        value_651 = _Cell("iban")
                        _stmt_stack[-1].append(value_651)
                        value_652 = "IBAN"
                        value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_652,))
                        _stmt_stack[-1].append(value_653)
                        value_654 = _Cell(value_653)
                        _stmt_stack[-1].append(value_654)
                        value_655 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_650, value_651, value_654)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_656 = local_t2p_l180_1b5db7117d_444
                        value_657 = _Cell(value_656)
                        _stmt_stack[-1].append(value_657)
                        value_658 = _Cell("jwt")
                        _stmt_stack[-1].append(value_658)
                        value_659 = "JWT"
                        value_660 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_659,))
                        _stmt_stack[-1].append(value_660)
                        value_661 = _Cell(value_660)
                        _stmt_stack[-1].append(value_661)
                        value_662 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_657, value_658, value_661)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_663 = local_t2p_l180_1b5db7117d_444
                        value_664 = _Cell(value_663)
                        _stmt_stack[-1].append(value_664)
                        value_665 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_665)
                        value_666 = "įvestis"
                        value_667 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_666,))
                        _stmt_stack[-1].append(value_667)
                        value_668 = _Cell(value_667)
                        _stmt_stack[-1].append(value_668)
                        value_669 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_664, value_665, value_668)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_670 = local_t2p_l180_1b5db7117d_444
                    value_671 = value_670
                value_672 = _Cell(value_671)
                _stmt_stack[-1].append(value_672)
                value_673 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_443, value_672)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_674 = local_t2p_l158_d72a5b5a82_23
                value_675 = _Cell(value_674)
                _stmt_stack[-1].append(value_675)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_676 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_676)
                        local_t2p_l181_d33c509333_676 = value_676
                        _roots.scopes[-1].append(local_t2p_l181_d33c509333_676)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_678 = local_t2p_l181_d33c509333_676
                        value_679 = _Cell(value_678)
                        _stmt_stack[-1].append(value_679)
                        value_680 = _Cell("nan")
                        _stmt_stack[-1].append(value_680)
                        value_681 = "NaN"
                        value_682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_681,))
                        _stmt_stack[-1].append(value_682)
                        value_683 = _Cell(value_682)
                        _stmt_stack[-1].append(value_683)
                        value_684 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_679, value_680, value_683)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_685 = local_t2p_l181_d33c509333_676
                        value_686 = _Cell(value_685)
                        _stmt_stack[-1].append(value_686)
                        value_687 = _Cell("number")
                        _stmt_stack[-1].append(value_687)
                        value_688 = "skaičius"
                        value_689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_688,))
                        _stmt_stack[-1].append(value_689)
                        value_690 = _Cell(value_689)
                        _stmt_stack[-1].append(value_690)
                        value_691 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_686, value_687, value_690)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_692 = local_t2p_l181_d33c509333_676
                        value_693 = _Cell(value_692)
                        _stmt_stack[-1].append(value_693)
                        value_694 = _Cell("bigint")
                        _stmt_stack[-1].append(value_694)
                        value_695 = "sveikasis skaičius"
                        value_696 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_695,))
                        _stmt_stack[-1].append(value_696)
                        value_697 = _Cell(value_696)
                        _stmt_stack[-1].append(value_697)
                        value_698 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_693, value_694, value_697)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_699 = local_t2p_l181_d33c509333_676
                        value_700 = _Cell(value_699)
                        _stmt_stack[-1].append(value_700)
                        value_701 = _Cell("string")
                        _stmt_stack[-1].append(value_701)
                        value_702 = "eilutė"
                        value_703 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_702,))
                        _stmt_stack[-1].append(value_703)
                        value_704 = _Cell(value_703)
                        _stmt_stack[-1].append(value_704)
                        value_705 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_700, value_701, value_704)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_706 = local_t2p_l181_d33c509333_676
                        value_707 = _Cell(value_706)
                        _stmt_stack[-1].append(value_707)
                        value_708 = _Cell("boolean")
                        _stmt_stack[-1].append(value_708)
                        value_709 = "loginė reikšmė"
                        value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_709,))
                        _stmt_stack[-1].append(value_710)
                        value_711 = _Cell(value_710)
                        _stmt_stack[-1].append(value_711)
                        value_712 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_707, value_708, value_711)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_713 = local_t2p_l181_d33c509333_676
                        value_714 = _Cell(value_713)
                        _stmt_stack[-1].append(value_714)
                        value_715 = _Cell("undefined")
                        _stmt_stack[-1].append(value_715)
                        value_716 = "neapibrėžta reikšmė"
                        value_717 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_716,))
                        _stmt_stack[-1].append(value_717)
                        value_718 = _Cell(value_717)
                        _stmt_stack[-1].append(value_718)
                        value_719 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_714, value_715, value_718)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_720 = local_t2p_l181_d33c509333_676
                        value_721 = _Cell(value_720)
                        _stmt_stack[-1].append(value_721)
                        value_722 = _Cell("function")
                        _stmt_stack[-1].append(value_722)
                        value_723 = "funkcija"
                        value_724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_723,))
                        _stmt_stack[-1].append(value_724)
                        value_725 = _Cell(value_724)
                        _stmt_stack[-1].append(value_725)
                        value_726 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_721, value_722, value_725)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_727 = local_t2p_l181_d33c509333_676
                        value_728 = _Cell(value_727)
                        _stmt_stack[-1].append(value_728)
                        value_729 = _Cell("symbol")
                        _stmt_stack[-1].append(value_729)
                        value_730 = "simbolis"
                        value_731 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_730,))
                        _stmt_stack[-1].append(value_731)
                        value_732 = _Cell(value_731)
                        _stmt_stack[-1].append(value_732)
                        value_733 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_728, value_729, value_732)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_734 = local_t2p_l181_d33c509333_676
                        value_735 = _Cell(value_734)
                        _stmt_stack[-1].append(value_735)
                        value_736 = _Cell("array")
                        _stmt_stack[-1].append(value_736)
                        value_737 = "masyvas"
                        value_738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_737,))
                        _stmt_stack[-1].append(value_738)
                        value_739 = _Cell(value_738)
                        _stmt_stack[-1].append(value_739)
                        value_740 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_735, value_736, value_739)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_741 = local_t2p_l181_d33c509333_676
                        value_742 = _Cell(value_741)
                        _stmt_stack[-1].append(value_742)
                        value_743 = _Cell("object")
                        _stmt_stack[-1].append(value_743)
                        value_744 = "objektas"
                        value_745 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_744,))
                        _stmt_stack[-1].append(value_745)
                        value_746 = _Cell(value_745)
                        _stmt_stack[-1].append(value_746)
                        value_747 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_742, value_743, value_746)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_748 = local_t2p_l181_d33c509333_676
                        value_749 = _Cell(value_748)
                        _stmt_stack[-1].append(value_749)
                        value_750 = _Cell("null")
                        _stmt_stack[-1].append(value_750)
                        value_751 = "nulinė reikšmė"
                        value_752 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_751,))
                        _stmt_stack[-1].append(value_752)
                        value_753 = _Cell(value_752)
                        _stmt_stack[-1].append(value_753)
                        value_754 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_749, value_750, value_753)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_755 = local_t2p_l181_d33c509333_676
                    value_756 = value_755
                value_757 = _Cell(value_756)
                _stmt_stack[-1].append(value_757)
                value_758 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_675, value_757)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_759 = _Cell("")
                _stmt_stack[-1].append(value_759)
                value_760 = _Cell(1.0)
                _stmt_stack[-1].append(value_760)
                value_761 = _Cell("(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Gautas tipas ${received}, o tikėtasi - instanceof ${issue.expected}`;\n                }\n                return `Gautas tipas ${received}, o tikėtasi - ${expected}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Privalo būti ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Privalo būti vienas iš ${util.joinValues(issue.values, \"|\")} pasirinkimų`;\n            case \"too_big\": {\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                const sizing = getSizing(issue.origin, getUnitTypeFromNumber(Number(issue.maximum)), issue.inclusive ?? false, \"smaller\");\n                if (sizing?.verb)\n                    return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} ${sizing.verb} ${issue.maximum.toString()} ${sizing.unit ?? \"elementų\"}`;\n                const adj = issue.inclusive ? \"ne didesnis kaip\" : \"mažesnis kaip\";\n                return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} turi būti ${adj} ${issue.maximum.toString()} ${sizing?.unit}`;\n            }\n            case \"too_small\": {\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                const sizing = getSizing(issue.origin, getUnitTypeFromNumber(Number(issue.minimum)), issue.inclusive ?? false, \"bigger\");\n                if (sizing?.verb)\n                    return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} ${sizing.verb} ${issue.minimum.toString()} ${sizing.unit ?? \"elementų\"}`;\n                const adj = issue.inclusive ? \"ne mažesnis kaip\" : \"didesnis kaip\";\n                return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} turi būti ${adj} ${issue.minimum.toString()} ${sizing?.unit}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `Eilutė privalo prasidėti \"${_issue.prefix}\"`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `Eilutė privalo pasibaigti \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Eilutė privalo įtraukti \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Eilutė privalo atitikti ${_issue.pattern}`;\n                return `Neteisingas ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Skaičius privalo būti ${issue.divisor} kartotinis.`;\n            case \"unrecognized_keys\":\n                return `Neatpažint${issue.keys.length > 1 ? \"i\" : \"as\"} rakt${issue.keys.length > 1 ? \"ai\" : \"as\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return \"Rastas klaidingas raktas\";\n            case \"invalid_union\":\n                return \"Klaidinga įvestis\";\n            case \"invalid_element\": {\n                const origin = TypeDictionary[issue.origin] ?? issue.origin;\n                return `${capitalizeFirstCharacter(origin ?? issue.origin ?? \"reikšmė\")} turi klaidingą įvestį`;\n            }\n            default:\n                return \"Klaidinga įvestis\";\n        }\n    }")
                _stmt_stack[-1].append(value_761)
                value_762 = _Cell(False)
                _stmt_stack[-1].append(value_762)
                value_763 = _Cell(True)
                _stmt_stack[-1].append(value_763)
                value_764 = local_t2p_l155_a896252f35_6
                value_765 = _Cell(value_764)
                _stmt_stack[-1].append(value_765)
                value_766 = local_t2p_l157_50fb04dc1b_19
                value_767 = _Cell(value_766)
                _stmt_stack[-1].append(value_767)
                value_768 = local_t2p_l158_d72a5b5a82_23
                value_769 = _Cell(value_768)
                _stmt_stack[-1].append(value_769)
                def value_770(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_ac4f82ef0a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_771 = capture0.get()
                        value_772 = _Cell(value_771)
                        value_773 = capture1.get()
                        value_774 = _Cell(value_773)
                        value_775 = capture2.get()
                        value_776 = _Cell(value_775)
                        return value_770(value_772, value_774, value_776)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ac4f82ef0a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ac4f82ef0a), (state, capture0, capture1, capture2,))
                value_777 = _roots.keep(value_770(value_765, value_767, value_769))
                value_778 = _Cell(value_777)
                _stmt_stack[-1].append(value_778)
                value_779 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_759, value_760, value_761, value_762, value_763, value_778)
                _stmt_stack[-1].append(value_779)
                _roots.operands[0].append(value_779)
                return value_779
            except (_Return, _Thrown) as _stmt_error:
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
                value_780 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_780)
                return value_780
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_10ad8130a2(state, local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10ad8130a2"
    with state._heap.frame(state, (local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l185_cf50a3ed13_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l182_cadb927072_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l183_c8ce4b4dfb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn____npm_cache_packages_e149b34141797f1bdf_d3ce02b982(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7720fda75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7720fda75(state, local_t2p_l186_9ff616a9ae_0, local_t2p_l187_a8ac76b31e_1, local_t2p_l188_42f5e9db0d_2, local_t2p_l189_8a5c294126_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7720fda75"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7720fda75, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7720fda75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7720fda75 = True
    with state._heap.frame(state, (local_t2p_l186_9ff616a9ae_0, local_t2p_l187_a8ac76b31e_1, local_t2p_l188_42f5e9db0d_2, local_t2p_l189_8a5c294126_3,)) as _roots:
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
                        local_t2p_l190_f685e4f0ec_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l190_f685e4f0ec_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("localeError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_6972ad08bc.get()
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
                                local_t2p_l191_cb775d94fb_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l191_cb775d94fb_17)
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
                    value_27 = local_t2p_l190_f685e4f0ec_5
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

def fn____npm_cache_packages_e149b34141797f1bdf_d39785eca0(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, local_t2p_l194_cfeac37c04_2, local_t2p_l195_c327a541d6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d39785eca0"
    with state._heap.frame(state, (local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, local_t2p_l194_cfeac37c04_2, local_t2p_l195_c327a541d6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l195_c327a541d6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l192_b4c235048b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l193_447a231ebb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l194_cfeac37c04_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_e149b34141797f1bdf_e7720fda75(state, value_6, value_8, value_10, value_12)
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

def fn____npm_cache_packages_e149b34141797f1bdf_7cfafb2331(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7cfafb2331"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e1a7825d2d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_de94b02d20(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_de94b02d20"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b21320d80a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d089f82dc2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d089f82dc2(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d089f82dc2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d089f82dc2, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d089f82dc2:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d089f82dc2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e1a7825d2d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_245775f6b9(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_245775f6b9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_245775f6b9), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_746c9cb843(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_746c9cb843, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_746c9cb843), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_e1a7825d2d.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_856f212647(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_856f212647, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_856f212647), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_d34cc6580d(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d34cc6580d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d34cc6580d), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe8449a4d = False
def fn____npm_cache_packages_e149b34141797f1bdf_bfe8449a4d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bfe8449a4d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe8449a4d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe8449a4d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfe8449a4d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("capitalizeFirstCharacter")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f10352313d = False
def fn____npm_cache_packages_e149b34141797f1bdf_f10352313d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f10352313d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f10352313d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f10352313d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f10352313d = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c5265a5b7e = False
def fn____npm_cache_packages_e149b34141797f1bdf_c5265a5b7e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c5265a5b7e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5265a5b7e, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5265a5b7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5265a5b7e = True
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
                        return fn____npm_cache_packages_e149b34141797f1bdf_d39785eca0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d39785eca0, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d39785eca0), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab144959c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab144959c7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab144959c7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab144959c7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab144959c7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab144959c7 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_c1215558a6(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c1215558a6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_d089f82dc2(state)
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
