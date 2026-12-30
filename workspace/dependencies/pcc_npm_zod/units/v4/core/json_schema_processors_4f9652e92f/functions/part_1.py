# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_2d74653f0e = False
def fn____npm_cache_packages_e149b34141797f1bdf_2d74653f0e(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2d74653f0e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d74653f0e, unit_0ff292b212bb, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d74653f0e:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d74653f0e = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("agg")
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
                value_9 = _Cell("def")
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
                value_13 = _Cell("list")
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
                value_17 = _Cell("bag")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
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
                value_21 = local_t2p_l5_b0cb50bf84_7.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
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
                    value_25 = local_t2p_l9_48b1474cb7_23
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l6_67104717c4_11
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4_683efe3e44_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("_zod")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("def")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l7_cf2c831fd4_15
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("_zod")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("traits")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l10_bfb1783f2d_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l10_bfb1783f2d_48
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = "has"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l11_3de17e38ad_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l10_bfb1783f2d_48
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l11_3de17e38ad_55
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l12_ce5cecb714_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l12_ce5cecb714_61
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l10_bfb1783f2d_48
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l11_3de17e38ad_55
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    with _roots.heap.scope_context:
                        try:
                            value_69 = "$ZodCheck"
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_71], 1)
                            local_t2p_l13_7c5e0b83ce_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l13_7c5e0b83ce_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                if value_80:
                    with _roots.heap.scope_context:
                        try:
                            value_82 = _Vector([], 0)
                            local_t2p_l14_1e0578a88a_82 = _roots.bind(_Cell(value_82))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_84 = local_t2p_l14_1e0578a88a_82.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l4_683efe3e44_3.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = value_84.capacity
                            try:
                                value_84.cells.append(_Cell(value_85))
                                value_87 = len(value_84.cells)
                                value_84.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                                if value_84.capacity != value_86:
                                    value_84.owner = object()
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
                        _stmt_stack.append([])
                        try:
                            value_88 = _roots.keep(local_t2p_l14_1e0578a88a_82)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l6_67104717c4_11
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell("checks")
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_93, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    local_t2p_l15_c11a0aeb31_95 = value_95
                                    _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_95)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_97 = local_t2p_l15_c11a0aeb31_95
                                value_98 = value_97.tag
                                value_99 = value_98 == 0
                                value_100 = value_99
                                if not value_99:
                                    value_101 = local_t2p_l15_c11a0aeb31_95
                                    value_102 = value_101.tag
                                    value_103 = value_102 == 1
                                    value_100 = value_103
                                if value_100:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_105 = _Vector([], 0)
                                            local_t2p_l16_0ee134e0ea_105 = _roots.bind(_Cell(value_105))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_107 = _roots.keep(local_t2p_l16_0ee134e0ea_105)
                                        value_108 = value_107
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_104 = value_110
                                else:
                                    value_111 = local_t2p_l15_c11a0aeb31_95
                                    value_104 = value_111
                                value_112 = _roots.keep(value_104)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_89, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = _roots.keep(local_t2p_l14_1e0578a88a_82)
                        value_116 = value_115
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_117)
                    _stmt_stack[-1].append(value_118)
                    value_81 = value_118
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_119 = local_t2p_l6_67104717c4_11
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell("checks")
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                            _stmt_stack[-1].append(value_124)
                            local_t2p_l17_abcbcd630c_124 = value_124
                            _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_124)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_126 = local_t2p_l17_abcbcd630c_124
                        value_127 = value_126.tag
                        value_128 = value_127 == 0
                        value_129 = value_128
                        if not value_128:
                            value_130 = local_t2p_l17_abcbcd630c_124
                            value_131 = value_130.tag
                            value_132 = value_131 == 1
                            value_129 = value_132
                        if value_129:
                            with _roots.heap.scope_context:
                                try:
                                    value_134 = _Vector([], 0)
                                    local_t2p_l18_8601e4b9fd_134 = _roots.bind(_Cell(value_134))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_136 = _roots.keep(local_t2p_l18_8601e4b9fd_134)
                                value_137 = value_136
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_138)
                            _stmt_stack[-1].append(value_139)
                            value_133 = value_139
                        else:
                            value_140 = local_t2p_l17_abcbcd630c_124
                            value_133 = value_140
                        value_141 = _roots.keep(value_133)
                    value_81 = value_141
                value_142 = _Cell(value_81)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_142)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_144 = local_t2p_l7_cf2c831fd4_15
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_147)
                        _stmt_stack[-1].append(value_148)
                        local_t2p_l19_4c1a73dcb3_148 = _roots.bind(_Cell(value_148))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l19_4c1a73dcb3_148.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(0.0)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_151, value_152)
                        local_t2p_l20_414de710bd_153 = value_153
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_155 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_157 = local_t2p_l20_414de710bd_153
                                            value_158 = value_157 >= 0.0
                                            value_159 = value_158
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_159:
                                            break
                                        try:
                                            def value_160():
                                                nonlocal local_t2p_l20_414de710bd_153
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_161 = local_t2p_l19_4c1a73dcb3_148.get()
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = local_t2p_l20_414de710bd_153
                                                        value_164 = _Cell(value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_162, value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        local_t2p_l21_5df930dc86_165 = value_165
                                                        _roots.scopes[-1].append(local_t2p_l21_5df930dc86_165)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_167 = state.global____npm_cache_packages_e149b34141797f1bdf_3178d93fb3.get()
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = _Cell(value_167)
                                                                _stmt_stack[-1].append(value_168)
                                                                value_169 = _Cell("contributors")
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_168, value_169)
                                                                _stmt_stack[-1].append(value_170)
                                                                local_t2p_l22_ac72df1520_170 = value_170
                                                                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_170)
                                                            with _roots.heap.statement_context:
                                                                value_172 = local_t2p_l22_ac72df1520_170
                                                                value_173 = _Cell(value_172)
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = local_t2p_l21_5df930dc86_165
                                                                value_175 = _Cell(value_174)
                                                                _stmt_stack[-1].append(value_175)
                                                                value_176 = _Cell("_zod")
                                                                _stmt_stack[-1].append(value_176)
                                                                value_177 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_175, value_176)
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = _Cell("def")
                                                                _stmt_stack[-1].append(value_179)
                                                                value_180 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_178, value_179)
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = _Cell(value_180)
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = _Cell("check")
                                                                _stmt_stack[-1].append(value_182)
                                                                value_183 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_181, value_182)
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = _Cell(value_183)
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_173, value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                local_t2p_l23_70c7383ef8_185 = value_185
                                                                _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_185)
                                                            with _roots.heap.statement_context:
                                                                value_187 = local_t2p_l22_ac72df1520_170
                                                                value_188 = _Cell(value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = local_t2p_l23_70c7383ef8_185
                                                                value_190 = _Cell(value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_188, value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                local_t2p_l24_80c640f929_191 = value_191
                                                                _roots.scopes[-1].append(local_t2p_l24_80c640f929_191)
                                                            value_193 = local_t2p_l24_80c640f929_191
                                                            value_194 = value_193.tag
                                                            value_195 = value_194 == 0
                                                            value_196 = value_195
                                                            if not value_195:
                                                                value_197 = local_t2p_l24_80c640f929_191
                                                                value_198 = value_197.tag
                                                                value_199 = value_198 == 1
                                                                value_196 = value_199
                                                            if value_196:
                                                                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_201)
                                                                value_200 = value_201
                                                            else:
                                                                value_202 = local_t2p_l24_80c640f929_191
                                                                value_203 = _Cell(value_202)
                                                                _stmt_stack[-1].append(value_203)
                                                                value_204 = local_t2p_l22_ac72df1520_170
                                                                value_205 = _Cell(value_204)
                                                                _stmt_stack[-1].append(value_205)
                                                                value_206 = local_t2p_l23_70c7383ef8_185
                                                                value_207 = _Cell(value_206)
                                                                _stmt_stack[-1].append(value_207)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_208 = local_t2p_l5_b0cb50bf84_7.get()
                                                                        _stmt_stack[-1].append(value_208)
                                                                        value_209 = _Cell(value_208)
                                                                        _stmt_stack[-1].append(value_209)
                                                                        value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                                                                        _stmt_stack[-1].append(value_210)
                                                                        value_211 = _Cell(value_210)
                                                                        _stmt_stack[-1].append(value_211)
                                                                        value_212 = local_t2p_l21_5df930dc86_165
                                                                        value_213 = _Cell(value_212)
                                                                        _stmt_stack[-1].append(value_213)
                                                                        value_214 = _Cell("_zod")
                                                                        _stmt_stack[-1].append(value_214)
                                                                        value_215 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_213, value_214)
                                                                        _stmt_stack[-1].append(value_215)
                                                                        value_216 = _Cell(value_215)
                                                                        _stmt_stack[-1].append(value_216)
                                                                        value_217 = _Cell("def")
                                                                        _stmt_stack[-1].append(value_217)
                                                                        value_218 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_216, value_217)
                                                                        _stmt_stack[-1].append(value_218)
                                                                        value_219 = _Cell(value_218)
                                                                        _stmt_stack[-1].append(value_219)
                                                                        value_220 = _roots.keep(_Vector([value_211, value_219], 2))
                                                                        local_t2p_l25_e68f9c066f_220 = _roots.bind(_Cell(value_220))
                                                                    value_222 = _roots.keep(local_t2p_l25_e68f9c066f_220)
                                                                    value_223 = value_222
                                                                value_224 = _Cell(value_223)
                                                                _stmt_stack[-1].append(value_224)
                                                                value_225 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_203, value_205, value_207, value_224)
                                                                _stmt_stack[-1].append(value_225)
                                                                value_200 = value_225
                                                            value_226 = _roots.keep(value_200)
                                            value_160()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_227():
                                                nonlocal local_t2p_l20_414de710bd_153
                                                _stmt_stack.append([])
                                                try:
                                                    value_228 = local_t2p_l19_4c1a73dcb3_148.get()
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = _Cell(value_228)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = local_t2p_l20_414de710bd_153
                                                    value_231 = value_230 + 1.0
                                                    value_232 = _Cell(value_231)
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_229, value_232)
                                                    local_t2p_l20_414de710bd_153 = value_233
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_227()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_156:
                                if value_156.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l26_3953cfda15_233 = _roots.bind(_Cell(value_156.value))
                                        with _roots.heap.statement_context:
                                            value_235 = None
                                            try:
                                                try:
                                                    def value_237():
                                                        nonlocal local_t2p_l20_414de710bd_153
                                                        with _roots.heap.statement_context:
                                                            value_238 = local_t2p_l19_4c1a73dcb3_148.get()
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = _Cell(value_238)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_239)
                                                    value_237()
                                                except _Thrown as value_236:
                                                    if value_236.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l27_bbe1d21ecf_240 = _roots.bind(_Cell(value_236.value))
                                                    else:
                                                        raise
                                            except BaseException as value_236:
                                                value_235 = value_236
                                            if not isinstance(value_235, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_235):
                                                        pass
                                                except BaseException as value_236:
                                                    value_235 = value_236
                                            if value_235 is not None:
                                                raise value_235
                                        _stmt_stack.append([])
                                        try:
                                            value_242 = local_t2p_l26_3953cfda15_233.get()
                                            _stmt_stack[-1].append(value_242)
                                            raise _Thrown("_exception_e18b50ad06c684", value_242, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_156:
                            value_155 = value_156
                        if not isinstance(value_155, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_155):
                                    _stmt_stack.append([])
                                    try:
                                        value_243 = local_t2p_l19_4c1a73dcb3_148.get()
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_244)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_156:
                                value_155 = value_156
                        if value_155 is not None:
                            raise value_155
            _stmt_stack.append([])
            try:
                value_246 = local_t2p_l8_73d7c64049_19
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = local_t2p_l4_683efe3e44_3.get()
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell("_zod")
                _stmt_stack[-1].append(value_250)
                value_251 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_249, value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell("bag")
                _stmt_stack[-1].append(value_253)
                value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_252, value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_247, value_255)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_257 = local_t2p_l8_73d7c64049_19
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell("minimum")
                _stmt_stack[-1].append(value_261)
                value_262 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_260, value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell("undefined")
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(True)
                _stmt_stack[-1].append(value_265)
                value_266 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_264, value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_263, value_267)
                value_269 = not (value_268)
                value_270 = value_269
                value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_270,))
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_272)
                if value_273:
                    _stmt_stack.append([])
                    try:
                        value_274 = state.global____npm_cache_packages_e149b34141797f1bdf_38e5255b4d.get()
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell("narrowMin")
                        _stmt_stack[-1].append(value_276)
                        value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_275, value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_281 = local_t2p_l5_b0cb50bf84_7.get()
                                _stmt_stack[-1].append(value_281)
                                value_282 = _Cell(value_281)
                                _stmt_stack[-1].append(value_282)
                                value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = _Cell(value_283)
                                _stmt_stack[-1].append(value_284)
                                value_285 = "minimum"
                                value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = local_t2p_l8_73d7c64049_19
                                value_289 = _Cell(value_288)
                                _stmt_stack[-1].append(value_289)
                                value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                _stmt_stack[-1].append(value_290)
                                value_291 = _Cell(value_290)
                                _stmt_stack[-1].append(value_291)
                                value_292 = _Cell("minimum")
                                _stmt_stack[-1].append(value_292)
                                value_293 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_291, value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = _Cell(value_293)
                                _stmt_stack[-1].append(value_294)
                                value_295 = _roots.keep(_Vector([value_284, value_287, value_294], 3))
                                local_t2p_l28_fa5f01525c_295 = _roots.bind(_Cell(value_295))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_297 = _roots.keep(local_t2p_l28_fa5f01525c_295)
                            value_298 = value_297
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell("narrowMin")
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(True)
                        _stmt_stack[-1].append(value_301)
                        value_302 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_278, value_280, value_299, value_300, value_301)
                        _stmt_stack[-1].append(value_302)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_303 = local_t2p_l8_73d7c64049_19
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell("exclusiveMinimum")
                _stmt_stack[-1].append(value_307)
                value_308 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_306, value_307)
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell("undefined")
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell(True)
                _stmt_stack[-1].append(value_311)
                value_312 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_310, value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_309, value_313)
                value_315 = not (value_314)
                value_316 = value_315
                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_316,))
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_318)
                if value_319:
                    _stmt_stack.append([])
                    try:
                        value_320 = state.global____npm_cache_packages_e149b34141797f1bdf_38e5255b4d.get()
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell("narrowMin")
                        _stmt_stack[-1].append(value_322)
                        value_323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_321, value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_327 = local_t2p_l5_b0cb50bf84_7.get()
                                _stmt_stack[-1].append(value_327)
                                value_328 = _Cell(value_327)
                                _stmt_stack[-1].append(value_328)
                                value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = _Cell(value_329)
                                _stmt_stack[-1].append(value_330)
                                value_331 = "exclusiveMinimum"
                                value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_331,))
                                _stmt_stack[-1].append(value_332)
                                value_333 = _Cell(value_332)
                                _stmt_stack[-1].append(value_333)
                                value_334 = local_t2p_l8_73d7c64049_19
                                value_335 = _Cell(value_334)
                                _stmt_stack[-1].append(value_335)
                                value_336 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_335)
                                _stmt_stack[-1].append(value_336)
                                value_337 = _Cell(value_336)
                                _stmt_stack[-1].append(value_337)
                                value_338 = _Cell("exclusiveMinimum")
                                _stmt_stack[-1].append(value_338)
                                value_339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_337, value_338)
                                _stmt_stack[-1].append(value_339)
                                value_340 = _Cell(value_339)
                                _stmt_stack[-1].append(value_340)
                                value_341 = _roots.keep(_Vector([value_330, value_333, value_340], 3))
                                local_t2p_l29_4c5d1997b2_341 = _roots.bind(_Cell(value_341))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_343 = _roots.keep(local_t2p_l29_4c5d1997b2_341)
                            value_344 = value_343
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell("narrowMin")
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell(True)
                        _stmt_stack[-1].append(value_347)
                        value_348 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_324, value_326, value_345, value_346, value_347)
                        _stmt_stack[-1].append(value_348)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_349 = local_t2p_l8_73d7c64049_19
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = _Cell("maximum")
                _stmt_stack[-1].append(value_353)
                value_354 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_352, value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell(value_354)
                _stmt_stack[-1].append(value_355)
                value_356 = _Cell("undefined")
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(True)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_356, value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_355, value_359)
                value_361 = not (value_360)
                value_362 = value_361
                value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_362,))
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_364)
                if value_365:
                    _stmt_stack.append([])
                    try:
                        value_366 = state.global____npm_cache_packages_e149b34141797f1bdf_853fab6c17.get()
                        _stmt_stack[-1].append(value_366)
                        value_367 = _Cell(value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = _Cell("narrowMax")
                        _stmt_stack[-1].append(value_368)
                        value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_367, value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_373 = local_t2p_l5_b0cb50bf84_7.get()
                                _stmt_stack[-1].append(value_373)
                                value_374 = _Cell(value_373)
                                _stmt_stack[-1].append(value_374)
                                value_375 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_374)
                                _stmt_stack[-1].append(value_375)
                                value_376 = _Cell(value_375)
                                _stmt_stack[-1].append(value_376)
                                value_377 = "maximum"
                                value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                                _stmt_stack[-1].append(value_378)
                                value_379 = _Cell(value_378)
                                _stmt_stack[-1].append(value_379)
                                value_380 = local_t2p_l8_73d7c64049_19
                                value_381 = _Cell(value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381)
                                _stmt_stack[-1].append(value_382)
                                value_383 = _Cell(value_382)
                                _stmt_stack[-1].append(value_383)
                                value_384 = _Cell("maximum")
                                _stmt_stack[-1].append(value_384)
                                value_385 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_383, value_384)
                                _stmt_stack[-1].append(value_385)
                                value_386 = _Cell(value_385)
                                _stmt_stack[-1].append(value_386)
                                value_387 = _roots.keep(_Vector([value_376, value_379, value_386], 3))
                                local_t2p_l30_f4b3324412_387 = _roots.bind(_Cell(value_387))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_389 = _roots.keep(local_t2p_l30_f4b3324412_387)
                            value_390 = value_389
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = _Cell("narrowMax")
                        _stmt_stack[-1].append(value_392)
                        value_393 = _Cell(True)
                        _stmt_stack[-1].append(value_393)
                        value_394 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_370, value_372, value_391, value_392, value_393)
                        _stmt_stack[-1].append(value_394)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_395 = local_t2p_l8_73d7c64049_19
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396)
                _stmt_stack[-1].append(value_397)
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell("exclusiveMaximum")
                _stmt_stack[-1].append(value_399)
                value_400 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_398, value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell(value_400)
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell("undefined")
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell(True)
                _stmt_stack[-1].append(value_403)
                value_404 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_402, value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                value_406 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_401, value_405)
                value_407 = not (value_406)
                value_408 = value_407
                value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_408,))
                _stmt_stack[-1].append(value_409)
                value_410 = _Cell(value_409)
                _stmt_stack[-1].append(value_410)
                value_411 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_410)
                if value_411:
                    _stmt_stack.append([])
                    try:
                        value_412 = state.global____npm_cache_packages_e149b34141797f1bdf_853fab6c17.get()
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = _Cell("narrowMax")
                        _stmt_stack[-1].append(value_414)
                        value_415 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_413, value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = _Cell(value_415)
                        _stmt_stack[-1].append(value_416)
                        value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_419 = local_t2p_l5_b0cb50bf84_7.get()
                                _stmt_stack[-1].append(value_419)
                                value_420 = _Cell(value_419)
                                _stmt_stack[-1].append(value_420)
                                value_421 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_420)
                                _stmt_stack[-1].append(value_421)
                                value_422 = _Cell(value_421)
                                _stmt_stack[-1].append(value_422)
                                value_423 = "exclusiveMaximum"
                                value_424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_423,))
                                _stmt_stack[-1].append(value_424)
                                value_425 = _Cell(value_424)
                                _stmt_stack[-1].append(value_425)
                                value_426 = local_t2p_l8_73d7c64049_19
                                value_427 = _Cell(value_426)
                                _stmt_stack[-1].append(value_427)
                                value_428 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_427)
                                _stmt_stack[-1].append(value_428)
                                value_429 = _Cell(value_428)
                                _stmt_stack[-1].append(value_429)
                                value_430 = _Cell("exclusiveMaximum")
                                _stmt_stack[-1].append(value_430)
                                value_431 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_429, value_430)
                                _stmt_stack[-1].append(value_431)
                                value_432 = _Cell(value_431)
                                _stmt_stack[-1].append(value_432)
                                value_433 = _roots.keep(_Vector([value_422, value_425, value_432], 3))
                                local_t2p_l31_c45a39a612_433 = _roots.bind(_Cell(value_433))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_435 = _roots.keep(local_t2p_l31_c45a39a612_433)
                            value_436 = value_435
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _Cell("narrowMax")
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell(True)
                        _stmt_stack[-1].append(value_439)
                        value_440 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_416, value_418, value_437, value_438, value_439)
                        _stmt_stack[-1].append(value_440)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_441 = local_t2p_l8_73d7c64049_19
                value_442 = _Cell(value_441)
                _stmt_stack[-1].append(value_442)
                value_443 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_442)
                _stmt_stack[-1].append(value_443)
                value_444 = _Cell(value_443)
                _stmt_stack[-1].append(value_444)
                value_445 = _Cell("multipleOf")
                _stmt_stack[-1].append(value_445)
                value_446 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_444, value_445)
                _stmt_stack[-1].append(value_446)
                value_447 = _Cell(value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = _Cell("undefined")
                _stmt_stack[-1].append(value_448)
                value_449 = _Cell(True)
                _stmt_stack[-1].append(value_449)
                value_450 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_448, value_449)
                _stmt_stack[-1].append(value_450)
                value_451 = _Cell(value_450)
                _stmt_stack[-1].append(value_451)
                value_452 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_447, value_451)
                value_453 = not (value_452)
                value_454 = value_453
                value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_454,))
                _stmt_stack[-1].append(value_455)
                value_456 = _Cell(value_455)
                _stmt_stack[-1].append(value_456)
                value_457 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_456)
                if value_457:
                    _stmt_stack.append([])
                    try:
                        value_458 = state.global____npm_cache_packages_e149b34141797f1bdf_dfcccc5f29.get()
                        _stmt_stack[-1].append(value_458)
                        value_459 = _Cell(value_458)
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell("addDivisor")
                        _stmt_stack[-1].append(value_460)
                        value_461 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_459, value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_463)
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_465 = local_t2p_l5_b0cb50bf84_7.get()
                                _stmt_stack[-1].append(value_465)
                                value_466 = _Cell(value_465)
                                _stmt_stack[-1].append(value_466)
                                value_467 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_466)
                                _stmt_stack[-1].append(value_467)
                                value_468 = _Cell(value_467)
                                _stmt_stack[-1].append(value_468)
                                value_469 = local_t2p_l8_73d7c64049_19
                                value_470 = _Cell(value_469)
                                _stmt_stack[-1].append(value_470)
                                value_471 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_470)
                                _stmt_stack[-1].append(value_471)
                                value_472 = _Cell(value_471)
                                _stmt_stack[-1].append(value_472)
                                value_473 = _Cell("multipleOf")
                                _stmt_stack[-1].append(value_473)
                                value_474 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_472, value_473)
                                _stmt_stack[-1].append(value_474)
                                value_475 = _Cell(value_474)
                                _stmt_stack[-1].append(value_475)
                                value_476 = _roots.keep(_Vector([value_468, value_475], 2))
                                local_t2p_l32_adacdc6612_476 = _roots.bind(_Cell(value_476))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_478 = _roots.keep(local_t2p_l32_adacdc6612_476)
                            value_479 = value_478
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell("addDivisor")
                        _stmt_stack[-1].append(value_481)
                        value_482 = _Cell(True)
                        _stmt_stack[-1].append(value_482)
                        value_483 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_462, value_464, value_480, value_481, value_482)
                        _stmt_stack[-1].append(value_483)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_484 = local_t2p_l8_73d7c64049_19
                value_485 = _Cell(value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_485)
                _stmt_stack[-1].append(value_486)
                value_487 = _Cell(value_486)
                _stmt_stack[-1].append(value_487)
                value_488 = _Cell("format")
                _stmt_stack[-1].append(value_488)
                value_489 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_487, value_488)
                _stmt_stack[-1].append(value_489)
                value_490 = _Cell(value_489)
                _stmt_stack[-1].append(value_490)
                value_491 = _Cell("undefined")
                _stmt_stack[-1].append(value_491)
                value_492 = _Cell(True)
                _stmt_stack[-1].append(value_492)
                value_493 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_491, value_492)
                _stmt_stack[-1].append(value_493)
                value_494 = _Cell(value_493)
                _stmt_stack[-1].append(value_494)
                value_495 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_490, value_494)
                value_496 = not (value_495)
                value_497 = value_496
                value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_497,))
                _stmt_stack[-1].append(value_498)
                value_499 = _Cell(value_498)
                _stmt_stack[-1].append(value_499)
                value_500 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_499)
                if value_500:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_501 = local_t2p_l5_b0cb50bf84_7.get()
                                _stmt_stack[-1].append(value_501)
                                value_502 = _Cell(value_501)
                                _stmt_stack[-1].append(value_502)
                                value_503 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_502)
                                _stmt_stack[-1].append(value_503)
                                value_504 = _Cell(value_503)
                                _stmt_stack[-1].append(value_504)
                                value_505 = _Cell("format")
                                _stmt_stack[-1].append(value_505)
                                value_506 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_504, value_505)
                                _stmt_stack[-1].append(value_506)
                                local_t2p_l33_2273933e52_506 = value_506
                                _roots.scopes[-1].append(local_t2p_l33_2273933e52_506)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_508 = local_t2p_l33_2273933e52_506
                            value_509 = value_508.tag
                            value_510 = value_509 == 0
                            value_511 = value_510
                            if not value_510:
                                value_512 = local_t2p_l33_2273933e52_506
                                value_513 = value_512.tag
                                value_514 = value_513 == 1
                                value_511 = value_514
                            if value_511:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_516 = local_t2p_l5_b0cb50bf84_7.get()
                                        _stmt_stack[-1].append(value_516)
                                        value_517 = _Cell(value_516)
                                        _stmt_stack[-1].append(value_517)
                                        value_518 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_517)
                                        _stmt_stack[-1].append(value_518)
                                        local_t2p_l34_ff37ecc8ca_518 = value_518
                                        _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_518)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_520 = "format"
                                        value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_520,))
                                        local_t2p_l35_b2aa569bbd_521 = value_521
                                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_521)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_523 = local_t2p_l8_73d7c64049_19
                                            value_524 = _Cell(value_523)
                                            _stmt_stack[-1].append(value_524)
                                            value_525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_524)
                                            _stmt_stack[-1].append(value_525)
                                            value_526 = _Cell(value_525)
                                            _stmt_stack[-1].append(value_526)
                                            value_527 = _Cell("format")
                                            _stmt_stack[-1].append(value_527)
                                            value_528 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_526, value_527)
                                            _stmt_stack[-1].append(value_528)
                                            local_t2p_l36_817f2a98e4_528 = value_528
                                            _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_528)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_530 = local_t2p_l34_ff37ecc8ca_518
                                            value_531 = _Cell(value_530)
                                            _stmt_stack[-1].append(value_531)
                                            value_532 = local_t2p_l35_b2aa569bbd_521
                                            value_533 = _Cell(value_532)
                                            _stmt_stack[-1].append(value_533)
                                            value_534 = local_t2p_l36_817f2a98e4_528
                                            value_535 = _Cell(value_534)
                                            _stmt_stack[-1].append(value_535)
                                            value_536 = _Cell(True)
                                            _stmt_stack[-1].append(value_536)
                                            value_537 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_531, value_533, value_535, value_536)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_538 = local_t2p_l36_817f2a98e4_528
                                        value_539 = value_538
                                    value_540 = _roots.keep(value_539)
                                value_515 = value_540
                            else:
                                value_541 = local_t2p_l33_2273933e52_506
                                value_515 = value_541
                            value_542 = _roots.keep(value_515)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_543 = local_t2p_l8_73d7c64049_19
                                value_544 = _Cell(value_543)
                                _stmt_stack[-1].append(value_544)
                                value_545 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_544)
                                _stmt_stack[-1].append(value_545)
                                value_546 = _Cell(value_545)
                                _stmt_stack[-1].append(value_546)
                                value_547 = _Cell("format")
                                _stmt_stack[-1].append(value_547)
                                value_548 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_546, value_547)
                                _stmt_stack[-1].append(value_548)
                                local_t2p_l37_91a9f6584d_548 = value_548
                                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_548)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_550 = local_t2p_l37_91a9f6584d_548
                                value_551 = _Cell(value_550)
                                _stmt_stack[-1].append(value_551)
                                value_552 = "includes"
                                value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_552,))
                                _stmt_stack[-1].append(value_553)
                                value_554 = _Cell(value_553)
                                _stmt_stack[-1].append(value_554)
                                value_555 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_551, value_554)
                                _stmt_stack[-1].append(value_555)
                                local_t2p_l38_1ba6fabe56_555 = value_555
                                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_555)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_557 = local_t2p_l37_91a9f6584d_548
                                value_558 = _Cell(value_557)
                                _stmt_stack[-1].append(value_558)
                                value_559 = local_t2p_l38_1ba6fabe56_555
                                value_560 = _Cell(value_559)
                                _stmt_stack[-1].append(value_560)
                                value_561 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_558, value_560)
                                _stmt_stack[-1].append(value_561)
                                local_t2p_l39_f5e4bdac94_561 = value_561
                                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_561)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_563 = local_t2p_l39_f5e4bdac94_561
                            value_564 = _Cell(value_563)
                            _stmt_stack[-1].append(value_564)
                            value_565 = local_t2p_l37_91a9f6584d_548
                            value_566 = _Cell(value_565)
                            _stmt_stack[-1].append(value_566)
                            value_567 = local_t2p_l38_1ba6fabe56_555
                            value_568 = _Cell(value_567)
                            _stmt_stack[-1].append(value_568)
                            with _roots.heap.scope_context:
                                try:
                                    value_569 = "int"
                                    value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_569,))
                                    value_571 = _Cell(value_570)
                                    value_572 = _Vector([value_571], 1)
                                    local_t2p_l40_8779ef86a9_572 = _roots.bind(_Cell(value_572))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_574 = _roots.keep(local_t2p_l40_8779ef86a9_572)
                                value_575 = value_574
                            value_576 = _Cell(value_575)
                            _stmt_stack[-1].append(value_576)
                            value_577 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_564, value_566, value_568, value_576)
                            _stmt_stack[-1].append(value_577)
                            value_578 = value_577
                        value_579 = _Cell(value_578)
                        _stmt_stack[-1].append(value_579)
                        value_580 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_579)
                        if value_580:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_581 = local_t2p_l5_b0cb50bf84_7.get()
                                        _stmt_stack[-1].append(value_581)
                                        value_582 = _Cell(value_581)
                                        _stmt_stack[-1].append(value_582)
                                        value_583 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_582)
                                        _stmt_stack[-1].append(value_583)
                                        local_t2p_l41_2e65edf862_583 = value_583
                                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_583)
                                    try:
                                        value_585 = "isInt"
                                        value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_585,))
                                        local_t2p_l42_cf6373f4d7_586 = value_586
                                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_586)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_588 = True
                                            value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_588,))
                                            local_t2p_l43_afdf41e8b9_589 = value_589
                                            _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_589)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_591 = local_t2p_l41_2e65edf862_583
                                            value_592 = _Cell(value_591)
                                            _stmt_stack[-1].append(value_592)
                                            value_593 = local_t2p_l42_cf6373f4d7_586
                                            value_594 = _Cell(value_593)
                                            _stmt_stack[-1].append(value_594)
                                            value_595 = local_t2p_l43_afdf41e8b9_589
                                            value_596 = _Cell(value_595)
                                            _stmt_stack[-1].append(value_596)
                                            value_597 = _Cell(True)
                                            _stmt_stack[-1].append(value_597)
                                            value_598 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_592, value_594, value_596, value_597)
                                        value_599 = local_t2p_l43_afdf41e8b9_589
                                        value_600 = value_599
                                    value_601 = _roots.keep(value_600)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_602 = local_t2p_l8_73d7c64049_19
                value_603 = _Cell(value_602)
                _stmt_stack[-1].append(value_603)
                value_604 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_603)
                _stmt_stack[-1].append(value_604)
                value_605 = _Cell(value_604)
                _stmt_stack[-1].append(value_605)
                value_606 = _Cell("mime")
                _stmt_stack[-1].append(value_606)
                value_607 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_605, value_606)
                _stmt_stack[-1].append(value_607)
                value_608 = _Cell(value_607)
                _stmt_stack[-1].append(value_608)
                value_609 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_608)
                if value_609:
                    _stmt_stack.append([])
                    try:
                        value_610 = state.global____npm_cache_packages_e149b34141797f1bdf_44390898b2.get()
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell(value_610)
                        _stmt_stack[-1].append(value_611)
                        value_612 = _Cell("intersectMime")
                        _stmt_stack[-1].append(value_612)
                        value_613 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_611, value_612)
                        _stmt_stack[-1].append(value_613)
                        value_614 = _Cell(value_613)
                        _stmt_stack[-1].append(value_614)
                        value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_615)
                        value_616 = _Cell(value_615)
                        _stmt_stack[-1].append(value_616)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_617 = local_t2p_l5_b0cb50bf84_7.get()
                                _stmt_stack[-1].append(value_617)
                                value_618 = _Cell(value_617)
                                _stmt_stack[-1].append(value_618)
                                value_619 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_618)
                                _stmt_stack[-1].append(value_619)
                                value_620 = _Cell(value_619)
                                _stmt_stack[-1].append(value_620)
                                value_621 = local_t2p_l8_73d7c64049_19
                                value_622 = _Cell(value_621)
                                _stmt_stack[-1].append(value_622)
                                value_623 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_622)
                                _stmt_stack[-1].append(value_623)
                                value_624 = _Cell(value_623)
                                _stmt_stack[-1].append(value_624)
                                value_625 = _Cell("mime")
                                _stmt_stack[-1].append(value_625)
                                value_626 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_624, value_625)
                                _stmt_stack[-1].append(value_626)
                                value_627 = _Cell(value_626)
                                _stmt_stack[-1].append(value_627)
                                value_628 = _roots.keep(_Vector([value_620, value_627], 2))
                                local_t2p_l44_98e87f3811_628 = _roots.bind(_Cell(value_628))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_630 = _roots.keep(local_t2p_l44_98e87f3811_628)
                            value_631 = value_630
                        value_632 = _Cell(value_631)
                        _stmt_stack[-1].append(value_632)
                        value_633 = _Cell("intersectMime")
                        _stmt_stack[-1].append(value_633)
                        value_634 = _Cell(True)
                        _stmt_stack[-1].append(value_634)
                        value_635 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_614, value_616, value_632, value_633, value_634)
                        _stmt_stack[-1].append(value_635)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_636 = local_t2p_l8_73d7c64049_19
                                value_637 = _Cell(value_636)
                                _stmt_stack[-1].append(value_637)
                                value_638 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_637)
                                _stmt_stack[-1].append(value_638)
                                value_639 = _Cell(value_638)
                                _stmt_stack[-1].append(value_639)
                                value_640 = _Cell("patterns")
                                _stmt_stack[-1].append(value_640)
                                value_641 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_639, value_640)
                                _stmt_stack[-1].append(value_641)
                                local_t2p_l45_43479e4ff3_641 = value_641
                                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_641)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_643 = local_t2p_l45_43479e4ff3_641
                            value_644 = value_643.tag
                            value_645 = value_644 == 0
                            value_646 = value_645
                            if not value_645:
                                value_647 = local_t2p_l45_43479e4ff3_641
                                value_648 = value_647.tag
                                value_649 = value_648 == 1
                                value_646 = value_649
                            if value_646:
                                with _roots.heap.scope_context:
                                    try:
                                        value_651 = _Vector([], 0)
                                        local_t2p_l46_1d7e83e9bb_651 = _roots.bind(_Cell(value_651))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_653 = _roots.keep(local_t2p_l46_1d7e83e9bb_651)
                                    value_654 = value_653
                                value_655 = _Cell(value_654)
                                _stmt_stack[-1].append(value_655)
                                value_656 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_655)
                                _stmt_stack[-1].append(value_656)
                                value_650 = value_656
                            else:
                                value_657 = local_t2p_l45_43479e4ff3_641
                                value_650 = value_657
                            value_658 = _roots.keep(value_650)
                        value_659 = _Cell(value_658)
                        _stmt_stack[-1].append(value_659)
                        value_660 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_659)
                        _stmt_stack[-1].append(value_660)
                        local_t2p_l47_e24738c294_660 = _roots.bind(_Cell(value_660))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_662 = local_t2p_l47_e24738c294_660.get()
                        _stmt_stack[-1].append(value_662)
                        value_663 = _Cell(value_662)
                        _stmt_stack[-1].append(value_663)
                        value_664 = _Cell(0.0)
                        _stmt_stack[-1].append(value_664)
                        value_665 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_663, value_664)
                        local_t2p_l48_6e13c3f6c3_665 = value_665
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_667 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_669 = local_t2p_l48_6e13c3f6c3_665
                                            value_670 = value_669 >= 0.0
                                            value_671 = value_670
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_671:
                                            break
                                        try:
                                            def value_672():
                                                nonlocal local_t2p_l48_6e13c3f6c3_665
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_673 = local_t2p_l47_e24738c294_660.get()
                                                        _stmt_stack[-1].append(value_673)
                                                        value_674 = _Cell(value_673)
                                                        _stmt_stack[-1].append(value_674)
                                                        value_675 = local_t2p_l48_6e13c3f6c3_665
                                                        value_676 = _Cell(value_675)
                                                        _stmt_stack[-1].append(value_676)
                                                        value_677 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_674, value_676)
                                                        _stmt_stack[-1].append(value_677)
                                                        local_t2p_l49_dfa465f779_677 = value_677
                                                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_677)
                                                    with _roots.heap.statement_context:
                                                        value_679 = state.global____npm_cache_packages_e149b34141797f1bdf_97dddb85d6.get()
                                                        _stmt_stack[-1].append(value_679)
                                                        value_680 = _Cell(value_679)
                                                        _stmt_stack[-1].append(value_680)
                                                        value_681 = _Cell("addPattern")
                                                        _stmt_stack[-1].append(value_681)
                                                        value_682 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_680, value_681)
                                                        _stmt_stack[-1].append(value_682)
                                                        value_683 = _Cell(value_682)
                                                        _stmt_stack[-1].append(value_683)
                                                        value_684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_684)
                                                        value_685 = _Cell(value_684)
                                                        _stmt_stack[-1].append(value_685)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_686 = local_t2p_l5_b0cb50bf84_7.get()
                                                                _stmt_stack[-1].append(value_686)
                                                                value_687 = _Cell(value_686)
                                                                _stmt_stack[-1].append(value_687)
                                                                value_688 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_687)
                                                                _stmt_stack[-1].append(value_688)
                                                                value_689 = _Cell(value_688)
                                                                _stmt_stack[-1].append(value_689)
                                                                value_690 = local_t2p_l49_dfa465f779_677
                                                                value_691 = _Cell(value_690)
                                                                _stmt_stack[-1].append(value_691)
                                                                value_692 = _roots.keep(_Vector([value_689, value_691], 2))
                                                                local_t2p_l50_a93244f920_692 = _roots.bind(_Cell(value_692))
                                                            value_694 = _roots.keep(local_t2p_l50_a93244f920_692)
                                                            value_695 = value_694
                                                        value_696 = _Cell(value_695)
                                                        _stmt_stack[-1].append(value_696)
                                                        value_697 = _Cell("addPattern")
                                                        _stmt_stack[-1].append(value_697)
                                                        value_698 = _Cell(True)
                                                        _stmt_stack[-1].append(value_698)
                                                        value_699 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_683, value_685, value_696, value_697, value_698)
                                                        _stmt_stack[-1].append(value_699)
                                            value_672()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_700():
                                                nonlocal local_t2p_l48_6e13c3f6c3_665
                                                _stmt_stack.append([])
                                                try:
                                                    value_701 = local_t2p_l47_e24738c294_660.get()
                                                    _stmt_stack[-1].append(value_701)
                                                    value_702 = _Cell(value_701)
                                                    _stmt_stack[-1].append(value_702)
                                                    value_703 = local_t2p_l48_6e13c3f6c3_665
                                                    value_704 = value_703 + 1.0
                                                    value_705 = _Cell(value_704)
                                                    _stmt_stack[-1].append(value_705)
                                                    value_706 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_702, value_705)
                                                    local_t2p_l48_6e13c3f6c3_665 = value_706
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_700()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_668:
                                if value_668.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l51_495981ac44_706 = _roots.bind(_Cell(value_668.value))
                                        with _roots.heap.statement_context:
                                            value_708 = None
                                            try:
                                                try:
                                                    def value_710():
                                                        nonlocal local_t2p_l48_6e13c3f6c3_665
                                                        with _roots.heap.statement_context:
                                                            value_711 = local_t2p_l47_e24738c294_660.get()
                                                            _stmt_stack[-1].append(value_711)
                                                            value_712 = _Cell(value_711)
                                                            _stmt_stack[-1].append(value_712)
                                                            value_713 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_712)
                                                    value_710()
                                                except _Thrown as value_709:
                                                    if value_709.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l52_4223434bf1_713 = _roots.bind(_Cell(value_709.value))
                                                    else:
                                                        raise
                                            except BaseException as value_709:
                                                value_708 = value_709
                                            if not isinstance(value_708, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_708):
                                                        pass
                                                except BaseException as value_709:
                                                    value_708 = value_709
                                            if value_708 is not None:
                                                raise value_708
                                        _stmt_stack.append([])
                                        try:
                                            value_715 = local_t2p_l51_495981ac44_706.get()
                                            _stmt_stack[-1].append(value_715)
                                            raise _Thrown("_exception_e18b50ad06c684", value_715, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_668:
                            value_667 = value_668
                        if not isinstance(value_667, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_667):
                                    _stmt_stack.append([])
                                    try:
                                        value_716 = local_t2p_l47_e24738c294_660.get()
                                        _stmt_stack[-1].append(value_716)
                                        value_717 = _Cell(value_716)
                                        _stmt_stack[-1].append(value_717)
                                        value_718 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_717)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_668:
                                value_667 = value_668
                        if value_667 is not None:
                            raise value_667
            _stmt_stack.append([])
            try:
                value_719 = local_t2p_l5_b0cb50bf84_7.get()
                _stmt_stack[-1].append(value_719)
                value_720 = _Cell(value_719)
                _stmt_stack[-1].append(value_720)
                value_721 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_720)
                _stmt_stack[-1].append(value_721)
                raise _Return(value_721)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_722 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_722)
                raise _Return(value_722)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26a5fcbecd = False
def fn____npm_cache_packages_e149b34141797f1bdf_26a5fcbecd(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2, local_t2p_l438_aa2616c465_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26a5fcbecd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26a5fcbecd, unit_b4c1e60142c7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26a5fcbecd:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26a5fcbecd = True
    with state._heap.frame(state, (local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2, local_t2p_l438_aa2616c465_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l438_aa2616c465_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l435_db9aa165d2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l436_f9299e6a57_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l438_aa2616c465_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l438_aa2616c465_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_d7be5f442c(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f1d27a328 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f1d27a328(state, local_t2p_l499_e1383f4d52_0, local_t2p_l500_93817ce5d7_1, local_t2p_l501_1fb8749e80_2, local_t2p_l502_99e128b1e4_3, local_t2p_l503_ed16e6bea3_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f1d27a328"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f1d27a328, unit_0ff292b212bb, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f1d27a328:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f1d27a328 = True
    with state._heap.frame(state, (local_t2p_l499_e1383f4d52_0, local_t2p_l500_93817ce5d7_1, local_t2p_l501_1fb8749e80_2, local_t2p_l502_99e128b1e4_3, local_t2p_l503_ed16e6bea3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_853fab6c17.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("narrowMax")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l502_99e128b1e4_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "maximum"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l503_ed16e6bea3_4.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("maximum")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _roots.keep(_Vector([value_14, value_17, value_22], 3))
                        local_t2p_l504_6040cb87d3_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l504_6040cb87d3_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("narrowMax")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c87835c50d = False
def fn____npm_cache_packages_e149b34141797f1bdf_c87835c50d(state, local_t2p_l542_38d677de85_0, local_t2p_l543_2f6cc98940_1, local_t2p_l544_4bfd037262_2, local_t2p_l545_923cc8f8e1_3, local_t2p_l546_a6850d7b55_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c87835c50d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c87835c50d, unit_0ff292b212bb, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c87835c50d:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c87835c50d = True
    with state._heap.frame(state, (local_t2p_l542_38d677de85_0, local_t2p_l543_2f6cc98940_1, local_t2p_l544_4bfd037262_2, local_t2p_l545_923cc8f8e1_3, local_t2p_l546_a6850d7b55_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_38e5255b4d.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("narrowMin")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l545_923cc8f8e1_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l546_a6850d7b55_4.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("inclusive")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                        if value_20:
                            value_22 = "minimum"
                            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                            _stmt_stack[-1].append(value_23)
                            value_21 = value_23
                        else:
                            value_24 = "exclusiveMinimum"
                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                            _stmt_stack[-1].append(value_25)
                            value_21 = value_25
                        value_26 = _Cell(value_21)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l546_a6850d7b55_4.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("value")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_14, value_26, value_31], 3))
                        local_t2p_l547_9596fa1b52_32 = _roots.bind(_Cell(value_32))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l547_9596fa1b52_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("narrowMin")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bda1b42e30 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bda1b42e30(state, local_t2p_l611_023b6f0a0f_0, local_t2p_l612_762577214f_1, local_t2p_l613_d8b1291d46_2, local_t2p_l614_a15f3c9119_3, local_t2p_l615_35d3ad9da5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bda1b42e30"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bda1b42e30, unit_0ff292b212bb, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bda1b42e30:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bda1b42e30 = True
    with state._heap.frame(state, (local_t2p_l611_023b6f0a0f_0, local_t2p_l612_762577214f_1, local_t2p_l613_d8b1291d46_2, local_t2p_l614_a15f3c9119_3, local_t2p_l615_35d3ad9da5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_44390898b2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("intersectMime")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l614_a15f3c9119_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l615_35d3ad9da5_4.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("mime")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_14, value_19], 2))
                        local_t2p_l616_95e6760c10_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l616_95e6760c10_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("intersectMime")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_24, value_25, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7c1573836 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7c1573836(state, local_t2p_l617_d121c3d9aa_0, local_t2p_l618_d76d2823e2_1, local_t2p_l619_1075a75d17_2, local_t2p_l620_e3a4465859_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7c1573836"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7c1573836, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7c1573836:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7c1573836 = True
    with state._heap.frame(state, (local_t2p_l617_d121c3d9aa_0, local_t2p_l618_d76d2823e2_1, local_t2p_l619_1075a75d17_2, local_t2p_l620_e3a4465859_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l620_e3a4465859_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l617_d121c3d9aa_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l618_d76d2823e2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l620_e3a4465859_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l620_e3a4465859_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_bda1b42e30(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3133192f1a = False
def fn____npm_cache_packages_e149b34141797f1bdf_3133192f1a(state, local_t2p_l652_5894f26a25_0, local_t2p_l653_07b27e793e_1, local_t2p_l654_678a640f03_2, local_t2p_l655_353af15445_3, local_t2p_l656_cd98ff9fb5_4, local_t2p_l657_7d4f4a1a81_5, local_t2p_l658_63d3135f75_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3133192f1a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3133192f1a, unit_0ff292b212bb, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_78b5434cbb1f, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f63d3f466c78, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3133192f1a:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_0 as unit_f63d3f466c78
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3133192f1a = True
    with state._heap.frame(state, (local_t2p_l652_5894f26a25_0, local_t2p_l653_07b27e793e_1, local_t2p_l654_678a640f03_2, local_t2p_l655_353af15445_3, local_t2p_l656_cd98ff9fb5_4, local_t2p_l657_7d4f4a1a81_5, local_t2p_l658_63d3135f75_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("json")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l659_baca5b472a_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("minimum")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l660_4f8a1c8e3f_14 = value_14
                _roots.scopes[-1].append(local_t2p_l660_4f8a1c8e3f_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("maximum")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l661_e945fede9b_18 = value_18
                _roots.scopes[-1].append(local_t2p_l661_e945fede9b_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("format")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l662_a458eb8ed8_22 = value_22
                _roots.scopes[-1].append(local_t2p_l662_a458eb8ed8_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("patterns")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l663_97fcd78a94_26 = value_26
                _roots.scopes[-1].append(local_t2p_l663_97fcd78a94_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("contentEncoding")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l664_0e5f0726fa_30 = value_30
                _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("laxFormat")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l665_f03452befc_34 = value_34
                _roots.scopes[-1].append(local_t2p_l665_f03452befc_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l659_baca5b472a_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l657_7d4f4a1a81_5.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = local_t2p_l659_baca5b472a_10.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l666_e16dd55cc3_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l666_e16dd55cc3_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = "type"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        local_t2p_l667_78a377b956_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l667_78a377b956_46)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_48 = "string"
                            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                            local_t2p_l668_105b601752_49 = value_49
                            _roots.scopes[-1].append(local_t2p_l668_105b601752_49)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l666_e16dd55cc3_43
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l667_78a377b956_46
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l668_105b601752_49
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(True)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_52, value_54, value_56, value_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = local_t2p_l668_105b601752_49
                        value_60 = value_59
                    value_61 = _roots.keep(value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:2786")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(1.0)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("function aggregateChecks(schema) {\n    const agg = {};\n    const def = schema._zod.def;\n    // a format schema is its own first check, same rule as $ZodType init\n    const list = schema._zod.traits.has(\"$ZodCheck\")\n        ? [schema, ...(def.checks ?? [])]\n        : (def.checks ?? []);\n    for (const ch of list)\n        contributors[ch._zod.def.check]?.(agg, ch._zod.def);\n    // reconcile with the bag so third-party onattach contributions still land; first-party residue is never tighter than the fold, so merging it back is idempotent for one and additive for the other\n    const bag = schema._zod.bag;\n    if (bag.minimum !== undefined)\n        narrowMin(agg, \"minimum\", bag.minimum);\n    if (bag.exclusiveMinimum !== undefined)\n        narrowMin(agg, \"exclusiveMinimum\", bag.exclusiveMinimum);\n    if (bag.maximum !== undefined)\n        narrowMax(agg, \"maximum\", bag.maximum);\n    if (bag.exclusiveMaximum !== undefined)\n        narrowMax(agg, \"exclusiveMaximum\", bag.exclusiveMaximum);\n    if (bag.multipleOf !== undefined)\n        addDivisor(agg, bag.multipleOf);\n    if (bag.format !== undefined) {\n        agg.format ?? (agg.format = bag.format);\n        if (bag.format.includes(\"int\"))\n            agg.isInt = true;\n    }\n    if (bag.mime)\n        intersectMime(agg, bag.mime);\n    for (const pattern of bag.patterns ?? [])\n        addPattern(agg, pattern);\n    return agg;\n}")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(True)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_68()
                    return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_62, value_63, value_64, value_65, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        value_75 = local_t2p_l655_353af15445_3.get()
                        value_76 = _Cell(value_75)
                        value_77 = _Vector([value_76], 1)
                        local_t2p_l669_b5eb9cb06d_77 = _roots.bind(_Cell(value_77))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l669_b5eb9cb06d_77)
                    value_80 = value_79
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(True)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_72, value_74, value_81, value_82, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_85)
                _stmt_stack[-1].append(value_86)
                local_t2p_l670_82db0306ec_86 = value_86
                _roots.scopes[-1].append(local_t2p_l670_82db0306ec_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l660_4f8a1c8e3f_14
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l670_82db0306ec_86
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("minimum")
                _stmt_stack[-1].append(value_92)
                value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = local_t2p_l661_e945fede9b_18
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l670_82db0306ec_86
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("maximum")
                _stmt_stack[-1].append(value_100)
                value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_99, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_97, value_102)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_104 = local_t2p_l662_a458eb8ed8_22
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l670_82db0306ec_86
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("format")
                _stmt_stack[-1].append(value_108)
                value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_105, value_110)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_112 = local_t2p_l663_97fcd78a94_26
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l670_82db0306ec_86
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("patterns")
                _stmt_stack[-1].append(value_116)
                value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_113, value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l664_0e5f0726fa_30
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l670_82db0306ec_86
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell("contentEncoding")
                _stmt_stack[-1].append(value_124)
                value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_123, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_121, value_126)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_128 = local_t2p_l665_f03452befc_34
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = local_t2p_l670_82db0306ec_86
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("laxFormat")
                _stmt_stack[-1].append(value_132)
                value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_131, value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_134)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_136 = local_t2p_l660_4f8a1c8e3f_14
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_139)
                value_141 = value_140
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = "number"
                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_143, value_146)
                value_148 = value_147
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_150)
                if value_151:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_152 = local_t2p_l659_baca5b472a_10.get()
                                _stmt_stack[-1].append(value_152)
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                                _stmt_stack[-1].append(value_154)
                                local_t2p_l671_de96e09137_154 = value_154
                                _roots.scopes[-1].append(local_t2p_l671_de96e09137_154)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_156 = "minLength"
                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                                local_t2p_l672_cebd02ed0f_157 = value_157
                                _roots.scopes[-1].append(local_t2p_l672_cebd02ed0f_157)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l660_4f8a1c8e3f_14
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_160)
                                    _stmt_stack[-1].append(value_161)
                                    local_t2p_l673_c96414d41c_161 = value_161
                                    _roots.scopes[-1].append(local_t2p_l673_c96414d41c_161)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_163 = local_t2p_l671_de96e09137_154
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = local_t2p_l672_cebd02ed0f_157
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = local_t2p_l673_c96414d41c_161
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(True)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_164, value_166, value_168, value_169)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_171 = local_t2p_l673_c96414d41c_161
                                value_172 = value_171
                            value_173 = _roots.keep(value_172)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_174 = local_t2p_l661_e945fede9b_18
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_177)
                value_179 = value_178
                value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = "number"
                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_181, value_184)
                value_186 = value_185
                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_186,))
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_188)
                if value_189:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_190 = local_t2p_l659_baca5b472a_10.get()
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191)
                                _stmt_stack[-1].append(value_192)
                                local_t2p_l674_d1ce2788bf_192 = value_192
                                _roots.scopes[-1].append(local_t2p_l674_d1ce2788bf_192)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_194 = "maxLength"
                                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
                                local_t2p_l675_4094721b58_195 = value_195
                                _roots.scopes[-1].append(local_t2p_l675_4094721b58_195)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_197 = local_t2p_l661_e945fede9b_18
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    local_t2p_l676_0cbaeab165_199 = value_199
                                    _roots.scopes[-1].append(local_t2p_l676_0cbaeab165_199)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_201 = local_t2p_l674_d1ce2788bf_192
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = local_t2p_l675_4094721b58_195
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = local_t2p_l676_0cbaeab165_199
                                    value_206 = _Cell(value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(True)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_202, value_204, value_206, value_207)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_209 = local_t2p_l676_0cbaeab165_199
                                value_210 = value_209
                            value_211 = _roots.keep(value_210)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_212 = local_t2p_l662_a458eb8ed8_22
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_215)
                if value_216:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_217 = local_t2p_l659_baca5b472a_10.get()
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                                _stmt_stack[-1].append(value_219)
                                local_t2p_l677_94601467aa_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l677_94601467aa_219)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_221 = "format"
                                value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                                local_t2p_l678_6c87c6a3ff_222 = value_222
                                _roots.scopes[-1].append(local_t2p_l678_6c87c6a3ff_222)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_224 = state.global____npm_cache_packages_e149b34141797f1bdf_c5389eb483.get()
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = _Cell(value_224)
                                            _stmt_stack[-1].append(value_225)
                                            value_226 = _Cell("formatMap")
                                            _stmt_stack[-1].append(value_226)
                                            value_227 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_225, value_226)
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = _Cell(value_227)
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = local_t2p_l662_a458eb8ed8_22
                                            value_230 = _Cell(value_229)
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = _Cell(value_231)
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_228, value_232)
                                            _stmt_stack[-1].append(value_233)
                                            local_t2p_l679_59386d15de_233 = value_233
                                            _roots.scopes[-1].append(local_t2p_l679_59386d15de_233)
                                        value_235 = local_t2p_l679_59386d15de_233
                                        value_236 = value_235.tag
                                        value_237 = value_236 == 0
                                        value_238 = value_237
                                        if not value_237:
                                            value_239 = local_t2p_l679_59386d15de_233
                                            value_240 = value_239.tag
                                            value_241 = value_240 == 1
                                            value_238 = value_241
                                        if value_238:
                                            value_243 = local_t2p_l662_a458eb8ed8_22
                                            value_244 = _Cell(value_243)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_244)
                                            _stmt_stack[-1].append(value_245)
                                            value_242 = value_245
                                        else:
                                            value_246 = local_t2p_l679_59386d15de_233
                                            value_242 = value_246
                                        value_247 = _roots.keep(value_242)
                                    local_t2p_l680_60d4bff0cf_247 = value_247
                                    _roots.scopes[-1].append(local_t2p_l680_60d4bff0cf_247)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_249 = local_t2p_l677_94601467aa_219
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = local_t2p_l678_6c87c6a3ff_222
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = local_t2p_l680_60d4bff0cf_247
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = _Cell(True)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_250, value_252, value_254, value_255)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_257 = local_t2p_l680_60d4bff0cf_247
                                value_258 = value_257
                            value_259 = _roots.keep(value_258)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_260 = local_t2p_l659_baca5b472a_10.get()
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell("format")
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_263, value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = ""
                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_266, value_269)
                        value_271 = value_270
                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_271,))
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_273)
                        if value_274:
                            _stmt_stack.append([])
                            try:
                                value_275 = local_t2p_l659_baca5b472a_10.get()
                                _stmt_stack[-1].append(value_275)
                                value_276 = _Cell(value_275)
                                _stmt_stack[-1].append(value_276)
                                value_277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = "format"
                                value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                                _stmt_stack[-1].append(value_280)
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = _Cell(True)
                                _stmt_stack[-1].append(value_282)
                                value_283 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_278, value_281, value_282)
                                value_284 = value_283
                                value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_284,))
                                _stmt_stack[-1].append(value_285)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_286 = local_t2p_l662_a458eb8ed8_22
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                                _stmt_stack[-1].append(value_288)
                                value_289 = _Cell(value_288)
                                _stmt_stack[-1].append(value_289)
                                value_290 = "time"
                                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                                _stmt_stack[-1].append(value_291)
                                value_292 = _Cell(value_291)
                                _stmt_stack[-1].append(value_292)
                                value_293 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_289, value_292)
                                value_294 = value_293
                                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_294,))
                                _stmt_stack[-1].append(value_295)
                                local_t2p_l681_68a5fc9c41_295 = value_295
                                _roots.scopes[-1].append(local_t2p_l681_68a5fc9c41_295)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_297 = local_t2p_l681_68a5fc9c41_295
                            value_298 = _Cell(value_297)
                            _stmt_stack[-1].append(value_298)
                            value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_298)
                            if value_299:
                                value_301 = local_t2p_l681_68a5fc9c41_295
                                value_300 = value_301
                            else:
                                value_302 = local_t2p_l665_f03452befc_34
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                                _stmt_stack[-1].append(value_304)
                                value_300 = value_304
                            value_305 = _roots.keep(value_300)
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_306)
                        if value_307:
                            _stmt_stack.append([])
                            try:
                                value_308 = local_t2p_l659_baca5b472a_10.get()
                                _stmt_stack[-1].append(value_308)
                                value_309 = _Cell(value_308)
                                _stmt_stack[-1].append(value_309)
                                value_310 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_309)
                                _stmt_stack[-1].append(value_310)
                                value_311 = _Cell(value_310)
                                _stmt_stack[-1].append(value_311)
                                value_312 = "format"
                                value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                _stmt_stack[-1].append(value_313)
                                value_314 = _Cell(value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = _Cell(True)
                                _stmt_stack[-1].append(value_315)
                                value_316 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_311, value_314, value_315)
                                value_317 = value_316
                                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_317,))
                                _stmt_stack[-1].append(value_318)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_319 = local_t2p_l664_0e5f0726fa_30
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_322)
                if value_323:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_324 = local_t2p_l659_baca5b472a_10.get()
                                _stmt_stack[-1].append(value_324)
                                value_325 = _Cell(value_324)
                                _stmt_stack[-1].append(value_325)
                                value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325)
                                _stmt_stack[-1].append(value_326)
                                local_t2p_l682_ba80ab6d2f_326 = value_326
                                _roots.scopes[-1].append(local_t2p_l682_ba80ab6d2f_326)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_328 = "contentEncoding"
                                value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_328,))
                                local_t2p_l683_80b808841d_329 = value_329
                                _roots.scopes[-1].append(local_t2p_l683_80b808841d_329)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_331 = local_t2p_l664_0e5f0726fa_30
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332)
                                    _stmt_stack[-1].append(value_333)
                                    local_t2p_l684_6b13b4dad6_333 = value_333
                                    _roots.scopes[-1].append(local_t2p_l684_6b13b4dad6_333)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_335 = local_t2p_l682_ba80ab6d2f_326
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = local_t2p_l683_80b808841d_329
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = local_t2p_l684_6b13b4dad6_333
                                    value_340 = _Cell(value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _Cell(True)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_336, value_338, value_340, value_341)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_343 = local_t2p_l684_6b13b4dad6_333
                                value_344 = value_343
                            value_345 = _roots.keep(value_344)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_346 = local_t2p_l663_97fcd78a94_26
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_347)
                        _stmt_stack[-1].append(value_348)
                        local_t2p_l685_bed57af6b0_348 = value_348
                        _roots.scopes[-1].append(local_t2p_l685_bed57af6b0_348)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_350 = local_t2p_l685_bed57af6b0_348
                    value_351 = _Cell(value_350)
                    _stmt_stack[-1].append(value_351)
                    value_352 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_351)
                    if value_352:
                        value_354 = local_t2p_l663_97fcd78a94_26
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell("size")
                        _stmt_stack[-1].append(value_358)
                        value_359 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_357, value_358)
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        value_361 = 0.0
                        value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_361,))
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = _Cell("Gt")
                        _stmt_stack[-1].append(value_364)
                        value_365 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_360, value_363, value_364)
                        value_366 = value_365
                        value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_366,))
                        _stmt_stack[-1].append(value_367)
                        value_353 = value_367
                    else:
                        value_368 = local_t2p_l685_bed57af6b0_348
                        value_353 = value_368
                    value_369 = _roots.keep(value_353)
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_370)
                if value_371:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_372 = _Cell("patternList")
                            _stmt_stack[-1].append(value_372)
                            value_373 = _Cell(False)
                            _stmt_stack[-1].append(value_373)
                            value_374 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_372, value_373)
                            _stmt_stack[-1].append(value_374)
                            local_t2p_l686_92366ffb5a_374 = _roots.bind(_Cell(value_374))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_376 = local_t2p_l686_92366ffb5a_374.get()
                            _stmt_stack[-1].append(value_376)
                            value_377 = _Cell(value_376)
                            _stmt_stack[-1].append(value_377)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_378 = _Vector([], 0)
                                            local_t2p_l687_bc56bf406b_378 = _roots.bind(_Cell(value_378))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_380 = _roots.keep(local_t2p_l687_bc56bf406b_378)
                                            value_381 = _Cell(value_380)
                                            _stmt_stack[-1].append(value_381)
                                            value_382 = local_t2p_l663_97fcd78a94_26
                                            value_383 = _Cell(value_382)
                                            _stmt_stack[-1].append(value_383)
                                            value_384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_383)
                                            _stmt_stack[-1].append(value_384)
                                            value_385 = _Cell(value_384)
                                            _stmt_stack[-1].append(value_385)
                                            value_386 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_381, value_385)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_387 = _roots.keep(local_t2p_l687_bc56bf406b_378)
                                        value_388 = value_387
                                    value_389 = _Cell(value_388)
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_389)
                                    _stmt_stack[-1].append(value_390)
                                    local_t2p_l688_493fa9e565_390 = value_390
                                    _roots.scopes[-1].append(local_t2p_l688_493fa9e565_390)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_392 = local_t2p_l688_493fa9e565_390
                                    value_393 = _Cell(value_392)
                                    _stmt_stack[-1].append(value_393)
                                    value_394 = "map"
                                    value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = _Cell(value_395)
                                    _stmt_stack[-1].append(value_396)
                                    value_397 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_393, value_396)
                                    _stmt_stack[-1].append(value_397)
                                    local_t2p_l689_b1b645e8d3_397 = value_397
                                    _roots.scopes[-1].append(local_t2p_l689_b1b645e8d3_397)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_399 = local_t2p_l688_493fa9e565_390
                                    value_400 = _Cell(value_399)
                                    _stmt_stack[-1].append(value_400)
                                    value_401 = local_t2p_l689_b1b645e8d3_397
                                    value_402 = _Cell(value_401)
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_400, value_402)
                                    _stmt_stack[-1].append(value_403)
                                    local_t2p_l690_e5fb00f723_403 = value_403
                                    _roots.scopes[-1].append(local_t2p_l690_e5fb00f723_403)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_405 = local_t2p_l690_e5fb00f723_403
                                value_406 = _Cell(value_405)
                                _stmt_stack[-1].append(value_406)
                                value_407 = local_t2p_l688_493fa9e565_390
                                value_408 = _Cell(value_407)
                                _stmt_stack[-1].append(value_408)
                                value_409 = local_t2p_l689_b1b645e8d3_397
                                value_410 = _Cell(value_409)
                                _stmt_stack[-1].append(value_410)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_411 = state.global____npm_cache_packages_e149b34141797f1bdf_c33c155d30.get()
                                        _stmt_stack[-1].append(value_411)
                                        value_412 = _Cell(value_411)
                                        _stmt_stack[-1].append(value_412)
                                        value_413 = _Cell("exactPattern")
                                        _stmt_stack[-1].append(value_413)
                                        value_414 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_412, value_413)
                                        _stmt_stack[-1].append(value_414)
                                        value_415 = _Cell(value_414)
                                        _stmt_stack[-1].append(value_415)
                                        value_416 = _roots.keep(_Vector([value_415], 1))
                                        local_t2p_l691_23161ab220_416 = _roots.bind(_Cell(value_416))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_418 = _roots.keep(local_t2p_l691_23161ab220_416)
                                    value_419 = value_418
                                value_420 = _Cell(value_419)
                                _stmt_stack[-1].append(value_420)
                                value_421 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_406, value_408, value_410, value_420)
                                _stmt_stack[-1].append(value_421)
                                value_422 = value_421
                            value_423 = _Cell(value_422)
                            _stmt_stack[-1].append(value_423)
                            value_424 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_377, value_423)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_425 = local_t2p_l686_92366ffb5a_374.get()
                            _stmt_stack[-1].append(value_425)
                            value_426 = _Cell(value_425)
                            _stmt_stack[-1].append(value_426)
                            value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426)
                            _stmt_stack[-1].append(value_427)
                            value_428 = _Cell(value_427)
                            _stmt_stack[-1].append(value_428)
                            value_429 = _Cell("length")
                            _stmt_stack[-1].append(value_429)
                            value_430 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_428, value_429)
                            _stmt_stack[-1].append(value_430)
                            value_431 = _Cell(value_430)
                            _stmt_stack[-1].append(value_431)
                            value_432 = 1.0
                            value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_432,))
                            _stmt_stack[-1].append(value_433)
                            value_434 = _Cell(value_433)
                            _stmt_stack[-1].append(value_434)
                            value_435 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_431, value_434)
                            value_436 = value_435
                            value_437 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_436,))
                            _stmt_stack[-1].append(value_437)
                            value_438 = _Cell(value_437)
                            _stmt_stack[-1].append(value_438)
                            value_439 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_438)
                            if value_439:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_440 = local_t2p_l659_baca5b472a_10.get()
                                            _stmt_stack[-1].append(value_440)
                                            value_441 = _Cell(value_440)
                                            _stmt_stack[-1].append(value_441)
                                            value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441)
                                            _stmt_stack[-1].append(value_442)
                                            local_t2p_l692_134db50d7d_442 = _roots.bind(_Cell(value_442))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_444 = "pattern"
                                            value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_444,))
                                            local_t2p_l693_291882e2f9_445 = _roots.bind(_Cell(value_445))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_447():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_448 = local_t2p_l686_92366ffb5a_374.get()
                                                    _stmt_stack[-1].append(value_448)
                                                    value_449 = _Cell(value_448)
                                                    _stmt_stack[-1].append(value_449)
                                                    value_450 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_449)
                                                    _stmt_stack[-1].append(value_450)
                                                    value_451 = _Cell(value_450)
                                                    _stmt_stack[-1].append(value_451)
                                                    value_452 = 0.0
                                                    value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_452,))
                                                    _stmt_stack[-1].append(value_453)
                                                    value_454 = _Cell(value_453)
                                                    _stmt_stack[-1].append(value_454)
                                                    value_455 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_451, value_454)
                                                    _stmt_stack[-1].append(value_455)
                                                    value_456 = _Cell(value_455)
                                                    _stmt_stack[-1].append(value_456)
                                                    value_457 = _Cell("source")
                                                    _stmt_stack[-1].append(value_457)
                                                    value_458 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_456, value_457)
                                                    _stmt_stack[-1].append(value_458)
                                                    local_t2p_l694_4663863b8a_458 = value_458
                                                    _roots.scopes[-1].append(local_t2p_l694_4663863b8a_458)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_460 = local_t2p_l692_134db50d7d_442.get()
                                                    _stmt_stack[-1].append(value_460)
                                                    value_461 = _Cell(value_460)
                                                    _stmt_stack[-1].append(value_461)
                                                    value_462 = local_t2p_l693_291882e2f9_445.get()
                                                    _stmt_stack[-1].append(value_462)
                                                    value_463 = _Cell(value_462)
                                                    _stmt_stack[-1].append(value_463)
                                                    value_464 = local_t2p_l694_4663863b8a_458
                                                    value_465 = _Cell(value_464)
                                                    _stmt_stack[-1].append(value_465)
                                                    value_466 = _Cell(True)
                                                    _stmt_stack[-1].append(value_466)
                                                    value_467 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_461, value_463, value_465, value_466)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_468 = local_t2p_l694_4663863b8a_458
                                                value_469 = value_468
                                            return value_469
                                        value_470 = _roots.keep(value_447())
                                        value_471 = value_470
                                except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.statement_context:
                                    value_472 = local_t2p_l686_92366ffb5a_374.get()
                                    _stmt_stack[-1].append(value_472)
                                    value_473 = _Cell(value_472)
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_473)
                                    _stmt_stack[-1].append(value_474)
                                    value_475 = _Cell(value_474)
                                    _stmt_stack[-1].append(value_475)
                                    value_476 = _Cell("length")
                                    _stmt_stack[-1].append(value_476)
                                    value_477 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_475, value_476)
                                    _stmt_stack[-1].append(value_477)
                                    value_478 = _Cell(value_477)
                                    _stmt_stack[-1].append(value_478)
                                    value_479 = 1.0
                                    value_480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_479,))
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = _Cell(value_480)
                                    _stmt_stack[-1].append(value_481)
                                    value_482 = _Cell("Gt")
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_478, value_481, value_482)
                                    value_484 = value_483
                                    value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_484,))
                                    _stmt_stack[-1].append(value_485)
                                    value_486 = _Cell(value_485)
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_486)
                                    if value_487:
                                        def value_488():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_489 = local_t2p_l659_baca5b472a_10.get()
                                                        _stmt_stack[-1].append(value_489)
                                                        value_490 = _Cell(value_489)
                                                        _stmt_stack[-1].append(value_490)
                                                        value_491 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_490)
                                                        _stmt_stack[-1].append(value_491)
                                                        local_t2p_l695_c036deef79_491 = value_491
                                                        _roots.scopes[-1].append(local_t2p_l695_c036deef79_491)
                                                    try:
                                                        value_493 = "allOf"
                                                        value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                                                        local_t2p_l696_cdc11a75b6_494 = value_494
                                                        _roots.scopes[-1].append(local_t2p_l696_cdc11a75b6_494)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_496 = _Vector([], 0)
                                                                    local_t2p_l697_7c5a81d2ed_496 = _roots.bind(_Cell(value_496))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_498 = _roots.keep(local_t2p_l697_7c5a81d2ed_496)
                                                                    value_499 = _Cell(value_498)
                                                                    _stmt_stack[-1].append(value_499)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_500 = local_t2p_l686_92366ffb5a_374.get()
                                                                            _stmt_stack[-1].append(value_500)
                                                                            value_501 = _Cell(value_500)
                                                                            _stmt_stack[-1].append(value_501)
                                                                            value_502 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_501)
                                                                            _stmt_stack[-1].append(value_502)
                                                                            local_t2p_l698_842daee19c_502 = value_502
                                                                            _roots.scopes[-1].append(local_t2p_l698_842daee19c_502)
                                                                        with _roots.heap.statement_context:
                                                                            value_504 = local_t2p_l698_842daee19c_502
                                                                            value_505 = _Cell(value_504)
                                                                            _stmt_stack[-1].append(value_505)
                                                                            value_506 = "map"
                                                                            value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_506,))
                                                                            _stmt_stack[-1].append(value_507)
                                                                            value_508 = _Cell(value_507)
                                                                            _stmt_stack[-1].append(value_508)
                                                                            value_509 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_505, value_508)
                                                                            _stmt_stack[-1].append(value_509)
                                                                            local_t2p_l699_7be156771c_509 = value_509
                                                                            _roots.scopes[-1].append(local_t2p_l699_7be156771c_509)
                                                                        with _roots.heap.statement_context:
                                                                            value_511 = local_t2p_l698_842daee19c_502
                                                                            value_512 = _Cell(value_511)
                                                                            _stmt_stack[-1].append(value_512)
                                                                            value_513 = local_t2p_l699_7be156771c_509
                                                                            value_514 = _Cell(value_513)
                                                                            _stmt_stack[-1].append(value_514)
                                                                            value_515 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_512, value_514)
                                                                            _stmt_stack[-1].append(value_515)
                                                                            local_t2p_l700_7aaa304b72_515 = value_515
                                                                            _roots.scopes[-1].append(local_t2p_l700_7aaa304b72_515)
                                                                        value_517 = local_t2p_l700_7aaa304b72_515
                                                                        value_518 = _Cell(value_517)
                                                                        _stmt_stack[-1].append(value_518)
                                                                        value_519 = local_t2p_l698_842daee19c_502
                                                                        value_520 = _Cell(value_519)
                                                                        _stmt_stack[-1].append(value_520)
                                                                        value_521 = local_t2p_l699_7be156771c_509
                                                                        value_522 = _Cell(value_521)
                                                                        _stmt_stack[-1].append(value_522)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_523 = _Cell("")
                                                                                _stmt_stack[-1].append(value_523)
                                                                                value_524 = _Cell(1.0)
                                                                                _stmt_stack[-1].append(value_524)
                                                                                value_525 = _Cell("(regex) => ({\n                    ...(ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\"\n                        ? { type: \"string\" }\n                        : {}),\n                    pattern: regex.source,\n                })")
                                                                                _stmt_stack[-1].append(value_525)
                                                                                value_526 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_526)
                                                                                value_527 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_527)
                                                                                value_528 = local_t2p_l656_cd98ff9fb5_4.get()
                                                                                _stmt_stack[-1].append(value_528)
                                                                                value_529 = _Cell(value_528)
                                                                                _stmt_stack[-1].append(value_529)
                                                                                def value_530(capture0):
                                                                                    def invoke(argument1, argument2, argument3, argument4):
                                                                                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_2b4eb4bb48(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                    def clone():
                                                                                        value_531 = capture0.get()
                                                                                        value_532 = _storage._copy_e18b50ad06c684(value_531, True)
                                                                                        value_533 = _Cell(value_532)
                                                                                        return value_530(value_533)
                                                                                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_2b4eb4bb48, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_2b4eb4bb48), (state, capture0,))
                                                                                value_534 = _roots.keep(value_530(value_529))
                                                                                value_535 = _Cell(value_534)
                                                                                _stmt_stack[-1].append(value_535)
                                                                                value_536 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_523, value_524, value_525, value_526, value_527, value_535)
                                                                                _stmt_stack[-1].append(value_536)
                                                                                value_537 = _Cell(value_536)
                                                                                _stmt_stack[-1].append(value_537)
                                                                                value_538 = _roots.keep(_Vector([value_537], 1))
                                                                                local_t2p_l701_5f794eb7c4_538 = _roots.bind(_Cell(value_538))
                                                                            value_540 = _roots.keep(local_t2p_l701_5f794eb7c4_538)
                                                                            value_541 = value_540
                                                                        value_542 = _Cell(value_541)
                                                                        _stmt_stack[-1].append(value_542)
                                                                        value_543 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_518, value_520, value_522, value_542)
                                                                        _stmt_stack[-1].append(value_543)
                                                                        value_544 = value_543
                                                                    value_545 = _Cell(value_544)
                                                                    _stmt_stack[-1].append(value_545)
                                                                    value_546 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_499, value_545)
                                                                value_547 = _roots.keep(local_t2p_l697_7c5a81d2ed_496)
                                                                value_548 = value_547
                                                            value_549 = _Cell(value_548)
                                                            _stmt_stack[-1].append(value_549)
                                                            value_550 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_549)
                                                            _stmt_stack[-1].append(value_550)
                                                            local_t2p_l702_aeca9e656a_550 = value_550
                                                            _roots.scopes[-1].append(local_t2p_l702_aeca9e656a_550)
                                                        with _roots.heap.statement_context:
                                                            value_552 = local_t2p_l695_c036deef79_491
                                                            value_553 = _Cell(value_552)
                                                            _stmt_stack[-1].append(value_553)
                                                            value_554 = local_t2p_l696_cdc11a75b6_494
                                                            value_555 = _Cell(value_554)
                                                            _stmt_stack[-1].append(value_555)
                                                            value_556 = local_t2p_l702_aeca9e656a_550
                                                            value_557 = _Cell(value_556)
                                                            _stmt_stack[-1].append(value_557)
                                                            value_558 = _Cell(True)
                                                            _stmt_stack[-1].append(value_558)
                                                            value_559 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_553, value_555, value_557, value_558)
                                                        value_560 = local_t2p_l702_aeca9e656a_550
                                                        value_561 = value_560
                                                    value_562 = _roots.keep(value_561)
                                        value_488()
                                    else:
                                        pass
                else:
                    pass
            try:
                value_563 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_563)
                return value_563
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ee7f064bdc = False
def fn____npm_cache_packages_e149b34141797f1bdf_ee7f064bdc(state, local_t2p_l816_7a38bb7514_0, local_t2p_l817_3c945fe32a_1, local_t2p_l818_9c61db4393_2, local_t2p_l819_ac1b72ef0e_3, local_t2p_l820_155c17c366_4, local_t2p_l821_1fd1a58e33_5, local_t2p_l822_2e65f76d5d_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ee7f064bdc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee7f064bdc, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee7f064bdc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee7f064bdc = True
    with state._heap.frame(state, (local_t2p_l816_7a38bb7514_0, local_t2p_l817_3c945fe32a_1, local_t2p_l818_9c61db4393_2, local_t2p_l819_ac1b72ef0e_3, local_t2p_l820_155c17c366_4, local_t2p_l821_1fd1a58e33_5, local_t2p_l822_2e65f76d5d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l821_1fd1a58e33_5.get()
                        local_t2p_l823_f61a35aebc_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l823_f61a35aebc_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_10 = "type"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        local_t2p_l824_24222d541b_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l824_24222d541b_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_13 = "boolean"
                            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                            local_t2p_l825_ee2860b1a6_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l825_ee2860b1a6_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l823_f61a35aebc_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l824_24222d541b_11
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l825_ee2860b1a6_14
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(True)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_17, value_19, value_21, value_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_24 = local_t2p_l825_ee2860b1a6_14
                        value_25 = value_24
                    value_26 = _roots.keep(value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_27)
                return value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_553eccf8e4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_553eccf8e4(state, local_t2p_l854_15d1a88b43_0, local_t2p_l855_9448e4b991_1, local_t2p_l856_5b0935ece8_2, local_t2p_l857_d26d744a14_3, local_t2p_l858_b94bc366e1_4, local_t2p_l859_766004e18a_5, local_t2p_l860_be2c5d7a16_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_553eccf8e4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_553eccf8e4, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_553eccf8e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_553eccf8e4 = True
    with state._heap.frame(state, (local_t2p_l854_15d1a88b43_0, local_t2p_l855_9448e4b991_1, local_t2p_l856_5b0935ece8_2, local_t2p_l857_d26d744a14_3, local_t2p_l858_b94bc366e1_4, local_t2p_l859_766004e18a_5, local_t2p_l860_be2c5d7a16_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l858_b94bc366e1_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("target")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "openapi-3.0"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_21 = local_t2p_l859_766004e18a_5.get()
                                local_t2p_l861_4b34706d3a_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l861_4b34706d3a_21)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_23 = "type"
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                                local_t2p_l862_a313879781_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l862_a313879781_24)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_26 = "string"
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                                    local_t2p_l863_185c50f04b_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l863_185c50f04b_27)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l861_4b34706d3a_21
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l862_a313879781_24
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l863_185c50f04b_27
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(True)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_30, value_32, value_34, value_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = local_t2p_l863_185c50f04b_27
                                value_38 = value_37
                            value_39 = _roots.keep(value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_40 = local_t2p_l859_766004e18a_5.get()
                                local_t2p_l864_9b48ecaf9c_40 = value_40
                                _roots.scopes[-1].append(local_t2p_l864_9b48ecaf9c_40)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_42 = "nullable"
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                local_t2p_l865_9958778c42_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l865_9958778c42_43)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_45 = True
                                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                                    local_t2p_l866_cb98f1d38d_46 = value_46
                                    _roots.scopes[-1].append(local_t2p_l866_cb98f1d38d_46)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l864_9b48ecaf9c_40
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l865_9958778c42_43
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l866_cb98f1d38d_46
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(True)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_49, value_51, value_53, value_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_56 = local_t2p_l866_cb98f1d38d_46
                                value_57 = value_56
                            value_58 = _roots.keep(value_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_59 = local_t2p_l859_766004e18a_5.get()
                                local_t2p_l867_d5f4830ac0_59 = value_59
                                _roots.scopes[-1].append(local_t2p_l867_d5f4830ac0_59)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_61 = "enum"
                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                local_t2p_l868_2819ecb2dc_62 = value_62
                                _roots.scopes[-1].append(local_t2p_l868_2819ecb2dc_62)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            value_65 = _Cell(value_64)
                                            value_66 = _Vector([value_65], 1)
                                            local_t2p_l869_068c6b426f_66 = _roots.bind(_Cell(value_66))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_68 = _roots.keep(local_t2p_l869_068c6b426f_66)
                                        value_69 = value_68
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l870_1c97df3b8c_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l870_1c97df3b8c_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l867_d5f4830ac0_59
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l868_2819ecb2dc_62
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = local_t2p_l870_1c97df3b8c_71
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(True)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_74, value_76, value_78, value_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = local_t2p_l870_1c97df3b8c_71
                                value_82 = value_81
                            value_83 = _roots.keep(value_82)
                    except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            try:
                                value_84 = local_t2p_l859_766004e18a_5.get()
                                local_t2p_l871_93477ab4a2_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l871_93477ab4a2_84)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_86 = "type"
                                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                local_t2p_l872_b37558516d_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l872_b37558516d_87)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = "null"
                                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                    local_t2p_l873_0f0d041dcc_90 = value_90
                                    _roots.scopes[-1].append(local_t2p_l873_0f0d041dcc_90)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_92 = local_t2p_l871_93477ab4a2_84
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l872_b37558516d_87
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = local_t2p_l873_0f0d041dcc_90
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(True)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_93, value_95, value_97, value_98)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_100 = local_t2p_l873_0f0d041dcc_90
                                value_101 = value_100
                            value_102 = _roots.keep(value_101)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_103)
                return value_103
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0064ee83a4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0064ee83a4(state, local_t2p_l1143_8eebfb4069_0, local_t2p_l1144_c87b11c899_1, local_t2p_l1145_410750a4d8_2, local_t2p_l1146_cfff42b6f7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0064ee83a4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0064ee83a4, unit_3d0c4d3b503e, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0064ee83a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0064ee83a4 = True
    with state._heap.frame(state, (local_t2p_l1143_8eebfb4069_0, local_t2p_l1144_c87b11c899_1, local_t2p_l1145_410750a4d8_2, local_t2p_l1146_cfff42b6f7_3,)) as _roots:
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
                        local_t2p_l1147_0f0441cc3f_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1147_0f0441cc3f_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1147_0f0441cc3f_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("contentMediaType")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1146_cfff42b6f7_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_8, value_9, value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = local_t2p_l1147_0f0441cc3f_5
                    value_14 = value_13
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_12426b491e = False
def fn____npm_cache_packages_e149b34141797f1bdf_12426b491e(state, local_t2p_l1152_98e9b8f484_0, local_t2p_l1153_6cd3bb7472_1, local_t2p_l1154_e0e91b4285_2, local_t2p_l1155_4e1c5f6b6a_3, local_t2p_l1156_b2736ff5fa_4, local_t2p_l1157_6c11c070c5_5, local_t2p_l1158_8d21511e14_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_12426b491e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_12426b491e, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_78b5434cbb1f, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_12426b491e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_12426b491e = True
    with state._heap.frame(state, (local_t2p_l1152_98e9b8f484_0, local_t2p_l1153_6cd3bb7472_1, local_t2p_l1154_e0e91b4285_2, local_t2p_l1155_4e1c5f6b6a_3, local_t2p_l1156_b2736ff5fa_4, local_t2p_l1157_6c11c070c5_5, local_t2p_l1158_8d21511e14_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("_json")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1159_12f04476ea_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1159_12f04476ea_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("minimum")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1160_6c8c034605_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1160_6c8c034605_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("maximum")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1161_eed74e8b28_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1161_eed74e8b28_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("mime")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1162_e6a8369cc0_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l1159_12f04476ea_10
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1157_6c11c070c5_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_29 = local_t2p_l1159_12f04476ea_10
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l1163_0385e4fdb4_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l1163_0385e4fdb4_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_33 = "type"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                        local_t2p_l1164_4b9bf41520_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l1164_4b9bf41520_34)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_36 = "string"
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            local_t2p_l1165_8bd52573a1_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l1165_8bd52573a1_37)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l1163_0385e4fdb4_31
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l1164_4b9bf41520_34
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l1165_8bd52573a1_37
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(True)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_40, value_42, value_44, value_45)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = local_t2p_l1165_8bd52573a1_37
                        value_48 = value_47
                    value_49 = _roots.keep(value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_50 = local_t2p_l1159_12f04476ea_10
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l1166_b1b476dc6f_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l1166_b1b476dc6f_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = "format"
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                        local_t2p_l1167_fd2efa5cf4_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l1167_fd2efa5cf4_55)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_57 = "binary"
                            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                            local_t2p_l1168_3f78e27409_58 = value_58
                            _roots.scopes[-1].append(local_t2p_l1168_3f78e27409_58)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_60 = local_t2p_l1166_b1b476dc6f_52
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l1167_fd2efa5cf4_55
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l1168_3f78e27409_58
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(True)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_61, value_63, value_65, value_66)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = local_t2p_l1168_3f78e27409_58
                        value_69 = value_68
                    value_70 = _roots.keep(value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_71 = local_t2p_l1159_12f04476ea_10
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l1169_09211bbcc4_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l1169_09211bbcc4_73)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_75 = "contentEncoding"
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                        local_t2p_l1170_35fe6f9258_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l1170_35fe6f9258_76)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_78 = "binary"
                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                            local_t2p_l1171_ea6239606a_79 = value_79
                            _roots.scopes[-1].append(local_t2p_l1171_ea6239606a_79)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_81 = local_t2p_l1169_09211bbcc4_73
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l1170_35fe6f9258_76
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l1171_ea6239606a_79
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(True)
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_82, value_84, value_86, value_87)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_89 = local_t2p_l1171_ea6239606a_79
                        value_90 = value_89
                    value_91 = _roots.keep(value_90)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_92 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:2786")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(1.0)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("function aggregateChecks(schema) {\n    const agg = {};\n    const def = schema._zod.def;\n    // a format schema is its own first check, same rule as $ZodType init\n    const list = schema._zod.traits.has(\"$ZodCheck\")\n        ? [schema, ...(def.checks ?? [])]\n        : (def.checks ?? []);\n    for (const ch of list)\n        contributors[ch._zod.def.check]?.(agg, ch._zod.def);\n    // reconcile with the bag so third-party onattach contributions still land; first-party residue is never tighter than the fold, so merging it back is idempotent for one and additive for the other\n    const bag = schema._zod.bag;\n    if (bag.minimum !== undefined)\n        narrowMin(agg, \"minimum\", bag.minimum);\n    if (bag.exclusiveMinimum !== undefined)\n        narrowMin(agg, \"exclusiveMinimum\", bag.exclusiveMinimum);\n    if (bag.maximum !== undefined)\n        narrowMax(agg, \"maximum\", bag.maximum);\n    if (bag.exclusiveMaximum !== undefined)\n        narrowMax(agg, \"exclusiveMaximum\", bag.exclusiveMaximum);\n    if (bag.multipleOf !== undefined)\n        addDivisor(agg, bag.multipleOf);\n    if (bag.format !== undefined) {\n        agg.format ?? (agg.format = bag.format);\n        if (bag.format.includes(\"int\"))\n            agg.isInt = true;\n    }\n    if (bag.mime)\n        intersectMime(agg, bag.mime);\n    for (const pattern of bag.patterns ?? [])\n        addPattern(agg, pattern);\n    return agg;\n}")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(True)
                _stmt_stack[-1].append(value_97)
                def value_98():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_98()
                    return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40), (state, ))
                value_99 = _roots.keep(value_98())
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_92, value_93, value_94, value_95, value_96, value_97, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                with _roots.heap.scope_context:
                    try:
                        value_105 = local_t2p_l1155_4e1c5f6b6a_3.get()
                        value_106 = _Cell(value_105)
                        value_107 = _Vector([value_106], 1)
                        local_t2p_l1172_1d2f792765_107 = _roots.bind(_Cell(value_107))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_109 = _roots.keep(local_t2p_l1172_1d2f792765_107)
                    value_110 = value_109
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(True)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_102, value_104, value_111, value_112, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_115)
                _stmt_stack[-1].append(value_116)
                local_t2p_l1173_1088a66643_116 = value_116
                _roots.scopes[-1].append(local_t2p_l1173_1088a66643_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l1160_6c8c034605_14
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l1173_1088a66643_116
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("minimum")
                _stmt_stack[-1].append(value_122)
                value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_124)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_126 = local_t2p_l1161_eed74e8b28_18
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l1173_1088a66643_116
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("maximum")
                _stmt_stack[-1].append(value_130)
                value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_129, value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_127, value_132)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_134 = local_t2p_l1162_e6a8369cc0_22.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l1173_1088a66643_116
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("mime")
                _stmt_stack[-1].append(value_138)
                value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_137, value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_135, value_140)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_142 = local_t2p_l1160_6c8c034605_14
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("undefined")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(True)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_146, value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_145, value_149)
                value_151 = not (value_150)
                value_152 = value_151
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_152,))
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_154)
                if value_155:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_156 = local_t2p_l1159_12f04476ea_10
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                                _stmt_stack[-1].append(value_158)
                                local_t2p_l1174_300cd6e339_158 = value_158
                                _roots.scopes[-1].append(local_t2p_l1174_300cd6e339_158)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_160 = "minLength"
                                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                                local_t2p_l1175_28e549dce9_161 = value_161
                                _roots.scopes[-1].append(local_t2p_l1175_28e549dce9_161)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_163 = local_t2p_l1160_6c8c034605_14
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164)
                                    _stmt_stack[-1].append(value_165)
                                    local_t2p_l1176_0132ea759c_165 = value_165
                                    _roots.scopes[-1].append(local_t2p_l1176_0132ea759c_165)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_167 = local_t2p_l1174_300cd6e339_158
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = local_t2p_l1175_28e549dce9_161
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = local_t2p_l1176_0132ea759c_165
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(True)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_168, value_170, value_172, value_173)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_175 = local_t2p_l1176_0132ea759c_165
                                value_176 = value_175
                            value_177 = _roots.keep(value_176)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_178 = local_t2p_l1161_eed74e8b28_18
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("undefined")
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(True)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_182, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_181, value_185)
                value_187 = not (value_186)
                value_188 = value_187
                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_188,))
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_190)
                if value_191:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_192 = local_t2p_l1159_12f04476ea_10
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                _stmt_stack[-1].append(value_194)
                                local_t2p_l1177_430b8f22ad_194 = value_194
                                _roots.scopes[-1].append(local_t2p_l1177_430b8f22ad_194)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_196 = "maxLength"
                                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                                local_t2p_l1178_c094519707_197 = value_197
                                _roots.scopes[-1].append(local_t2p_l1178_c094519707_197)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_199 = local_t2p_l1161_eed74e8b28_18
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200)
                                    _stmt_stack[-1].append(value_201)
                                    local_t2p_l1179_e093c216ba_201 = value_201
                                    _roots.scopes[-1].append(local_t2p_l1179_e093c216ba_201)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_203 = local_t2p_l1177_430b8f22ad_194
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = local_t2p_l1178_c094519707_197
                                    value_206 = _Cell(value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = local_t2p_l1179_e093c216ba_201
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell(True)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_204, value_206, value_208, value_209)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_211 = local_t2p_l1179_e093c216ba_201
                                value_212 = value_211
                            value_213 = _roots.keep(value_212)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_214 = local_t2p_l1162_e6a8369cc0_22.get()
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_217)
                value_219 = not (value_218)
                value_220 = value_219
                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_220,))
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_222)
                if value_223:
                    try:
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_224)
                        return value_224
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
            with _roots.heap.statement_context:
                value_225 = local_t2p_l1162_e6a8369cc0_22.get()
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("length")
                _stmt_stack[-1].append(value_229)
                value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_228, value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = 0.0
                value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_232,))
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_231, value_234)
                value_236 = value_235
                value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_236,))
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_238)
                if value_239:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_240 = local_t2p_l1159_12f04476ea_10
                                value_241 = _Cell(value_240)
                                _stmt_stack[-1].append(value_241)
                                value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241)
                                _stmt_stack[-1].append(value_242)
                                local_t2p_l1180_69ee3a64e9_242 = value_242
                                _roots.scopes[-1].append(local_t2p_l1180_69ee3a64e9_242)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_244 = "not"
                                value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                local_t2p_l1181_a60fc97425_245 = value_245
                                _roots.scopes[-1].append(local_t2p_l1181_a60fc97425_245)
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
                                            value_247 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_247)
                                            local_t2p_l1182_251035fd7c_247 = value_247
                                            _roots.scopes[-1].append(local_t2p_l1182_251035fd7c_247)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_249 = local_t2p_l1182_251035fd7c_247
                                        value_250 = value_249
                                    local_t2p_l1183_8fe28f77ba_250 = value_250
                                    _roots.scopes[-1].append(local_t2p_l1183_8fe28f77ba_250)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_252 = local_t2p_l1180_69ee3a64e9_242
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = local_t2p_l1181_a60fc97425_245
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = local_t2p_l1183_8fe28f77ba_250
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell(True)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_253, value_255, value_257, value_258)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_260 = local_t2p_l1183_8fe28f77ba_250
                                value_261 = value_260
                            value_262 = _roots.keep(value_261)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_263 = local_t2p_l1162_e6a8369cc0_22.get()
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell("length")
                        _stmt_stack[-1].append(value_267)
                        value_268 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_266, value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = 1.0
                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_270,))
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_269, value_272)
                        value_274 = value_273
                        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_274,))
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell(value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_276)
                        if value_277:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_278 = local_t2p_l1159_12f04476ea_10
                                        value_279 = _Cell(value_278)
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279)
                                        _stmt_stack[-1].append(value_280)
                                        local_t2p_l1184_b10d0301a2_280 = value_280
                                        _roots.scopes[-1].append(local_t2p_l1184_b10d0301a2_280)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_282 = "contentMediaType"
                                        value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                                        local_t2p_l1185_7b73861719_283 = value_283
                                        _roots.scopes[-1].append(local_t2p_l1185_7b73861719_283)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_285 = local_t2p_l1162_e6a8369cc0_22.get()
                                            _stmt_stack[-1].append(value_285)
                                            value_286 = _Cell(value_285)
                                            _stmt_stack[-1].append(value_286)
                                            value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286)
                                            _stmt_stack[-1].append(value_287)
                                            value_288 = _Cell(value_287)
                                            _stmt_stack[-1].append(value_288)
                                            value_289 = 0.0
                                            value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_289,))
                                            _stmt_stack[-1].append(value_290)
                                            value_291 = _Cell(value_290)
                                            _stmt_stack[-1].append(value_291)
                                            value_292 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_288, value_291)
                                            _stmt_stack[-1].append(value_292)
                                            local_t2p_l1186_950a6d2e5f_292 = value_292
                                            _roots.scopes[-1].append(local_t2p_l1186_950a6d2e5f_292)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_294 = local_t2p_l1184_b10d0301a2_280
                                            value_295 = _Cell(value_294)
                                            _stmt_stack[-1].append(value_295)
                                            value_296 = local_t2p_l1185_7b73861719_283
                                            value_297 = _Cell(value_296)
                                            _stmt_stack[-1].append(value_297)
                                            value_298 = local_t2p_l1186_950a6d2e5f_292
                                            value_299 = _Cell(value_298)
                                            _stmt_stack[-1].append(value_299)
                                            value_300 = _Cell(True)
                                            _stmt_stack[-1].append(value_300)
                                            value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_295, value_297, value_299, value_300)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_302 = local_t2p_l1186_950a6d2e5f_292
                                        value_303 = value_302
                                    value_304 = _roots.keep(value_303)
                            except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_305 = local_t2p_l1159_12f04476ea_10
                                        value_306 = _Cell(value_305)
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306)
                                        _stmt_stack[-1].append(value_307)
                                        local_t2p_l1187_2a81d63ded_307 = value_307
                                        _roots.scopes[-1].append(local_t2p_l1187_2a81d63ded_307)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_309 = "anyOf"
                                        value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_309,))
                                        local_t2p_l1188_6e0034f751_310 = value_310
                                        _roots.scopes[-1].append(local_t2p_l1188_6e0034f751_310)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_312():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_313 = local_t2p_l1162_e6a8369cc0_22.get()
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = _Cell(value_313)
                                                        _stmt_stack[-1].append(value_314)
                                                        value_315 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_314)
                                                        _stmt_stack[-1].append(value_315)
                                                        local_t2p_l1189_3bb59b895a_315 = value_315
                                                        _roots.scopes[-1].append(local_t2p_l1189_3bb59b895a_315)
                                                    with _roots.heap.statement_context:
                                                        value_317 = local_t2p_l1189_3bb59b895a_315
                                                        value_318 = _Cell(value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = "map"
                                                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = _Cell(value_320)
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_318, value_321)
                                                        _stmt_stack[-1].append(value_322)
                                                        local_t2p_l1190_7168b3a1f4_322 = value_322
                                                        _roots.scopes[-1].append(local_t2p_l1190_7168b3a1f4_322)
                                                    with _roots.heap.statement_context:
                                                        value_324 = local_t2p_l1189_3bb59b895a_315
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = local_t2p_l1190_7168b3a1f4_322
                                                        value_327 = _Cell(value_326)
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_325, value_327)
                                                        _stmt_stack[-1].append(value_328)
                                                        local_t2p_l1191_f17017950f_328 = value_328
                                                        _roots.scopes[-1].append(local_t2p_l1191_f17017950f_328)
                                                    value_330 = local_t2p_l1191_f17017950f_328
                                                    value_331 = _Cell(value_330)
                                                    _stmt_stack[-1].append(value_331)
                                                    value_332 = local_t2p_l1189_3bb59b895a_315
                                                    value_333 = _Cell(value_332)
                                                    _stmt_stack[-1].append(value_333)
                                                    value_334 = local_t2p_l1190_7168b3a1f4_322
                                                    value_335 = _Cell(value_334)
                                                    _stmt_stack[-1].append(value_335)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_336 = _Cell("")
                                                            _stmt_stack[-1].append(value_336)
                                                            value_337 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_337)
                                                            value_338 = _Cell("(m) => ({ contentMediaType: m })")
                                                            _stmt_stack[-1].append(value_338)
                                                            value_339 = _Cell(False)
                                                            _stmt_stack[-1].append(value_339)
                                                            value_340 = _Cell(True)
                                                            _stmt_stack[-1].append(value_340)
                                                            def value_341():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_341()
                                                                return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_5c5c2df2b0), (state, ))
                                                            value_342 = _roots.keep(value_341())
                                                            value_343 = _Cell(value_342)
                                                            _stmt_stack[-1].append(value_343)
                                                            value_344 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_336, value_337, value_338, value_339, value_340, value_343)
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = _Cell(value_344)
                                                            _stmt_stack[-1].append(value_345)
                                                            value_346 = _roots.keep(_Vector([value_345], 1))
                                                            local_t2p_l1192_c7aab0fa79_346 = _roots.bind(_Cell(value_346))
                                                        value_348 = _roots.keep(local_t2p_l1192_c7aab0fa79_346)
                                                        value_349 = value_348
                                                    value_350 = _Cell(value_349)
                                                    _stmt_stack[-1].append(value_350)
                                                    value_351 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_331, value_333, value_335, value_350)
                                                    _stmt_stack[-1].append(value_351)
                                                    value_352 = value_351
                                                return value_352
                                            value_353 = _roots.keep(value_312())
                                            local_t2p_l1193_dbd913d0dd_353 = value_353
                                            _roots.scopes[-1].append(local_t2p_l1193_dbd913d0dd_353)
                                        _stmt_stack.append([])
                                        try:
                                            value_355 = local_t2p_l1187_2a81d63ded_307
                                            value_356 = _Cell(value_355)
                                            _stmt_stack[-1].append(value_356)
                                            value_357 = local_t2p_l1188_6e0034f751_310
                                            value_358 = _Cell(value_357)
                                            _stmt_stack[-1].append(value_358)
                                            value_359 = local_t2p_l1193_dbd913d0dd_353
                                            value_360 = _Cell(value_359)
                                            _stmt_stack[-1].append(value_360)
                                            value_361 = _Cell(True)
                                            _stmt_stack[-1].append(value_361)
                                            value_362 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_356, value_358, value_360, value_361)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_363 = local_t2p_l1193_dbd913d0dd_353
                                        value_364 = value_363
                                    value_365 = _roots.keep(value_364)
            try:
                value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_366)
                return value_366
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_045d4b33c9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_045d4b33c9(state, local_t2p_l1194_eb8a6869ea_0, local_t2p_l1195_3eea0226e0_1, local_t2p_l1196_a0afc2fcaa_2, local_t2p_l1197_7d28133d04_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_045d4b33c9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_045d4b33c9, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_045d4b33c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_045d4b33c9 = True
    with state._heap.frame(state, (local_t2p_l1194_eb8a6869ea_0, local_t2p_l1195_3eea0226e0_1, local_t2p_l1196_a0afc2fcaa_2, local_t2p_l1197_7d28133d04_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1197_7d28133d04_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1194_eb8a6869ea_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1195_3eea0226e0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1197_7d28133d04_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1197_7d28133d04_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1197_7d28133d04_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1197_7d28133d04_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn____npm_cache_packages_e149b34141797f1bdf_12426b491e(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19943d6b56 = False
def fn____npm_cache_packages_e149b34141797f1bdf_19943d6b56(state, local_t2p_l1308_189a6aafe6_0, local_t2p_l1309_270e541cf8_1, local_t2p_l1310_3613d8cd44_2, local_t2p_l1311_97e8d11cca_3, local_t2p_l1312_27ee713011_4, local_t2p_l1313_2e9ecc8816_5, local_t2p_l1314_037bf3f312_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19943d6b56"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19943d6b56, unit_1cd8e40752bf, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b4c1e60142c7, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19943d6b56:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19943d6b56 = True
    with state._heap.frame(state, (local_t2p_l1308_189a6aafe6_0, local_t2p_l1309_270e541cf8_1, local_t2p_l1310_3613d8cd44_2, local_t2p_l1311_97e8d11cca_3, local_t2p_l1312_27ee713011_4, local_t2p_l1313_2e9ecc8816_5, local_t2p_l1314_037bf3f312_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("json")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1315_6d85839cc5_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("def")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1316_94b83c0777_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("shape")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1317_65ba9e4b78_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("symbolKeys")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1318_7602cd944c_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1318_7602cd944c_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("requiredKeys")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1319_8e6c12d567_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l1315_6d85839cc5_10.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1313_2e9ecc8816_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l1316_94b83c0777_14.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1311_97e8d11cca_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("_zod")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("def")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l1317_65ba9e4b78_18.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l1316_94b83c0777_14.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("shape")
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l1318_7602cd944c_22
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_56 = _Cell("Object")
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(True)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_56, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l1320_0e63055124_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l1320_0e63055124_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l1320_0e63055124_58
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = "getOwnPropertySymbols"
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_61, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l1321_25514f801d_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l1321_25514f801d_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l1320_0e63055124_58
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l1321_25514f801d_65
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_68, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l1322_756a391089_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l1322_756a391089_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = local_t2p_l1322_756a391089_71
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = local_t2p_l1320_0e63055124_58
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l1321_25514f801d_65
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_79 = local_t2p_l1317_65ba9e4b78_18.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _roots.keep(_Vector([value_82], 1))
                            local_t2p_l1323_d093f98300_83 = _roots.bind(_Cell(value_83))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_85 = _roots.keep(local_t2p_l1323_d093f98300_83)
                        value_86 = value_85
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_74, value_76, value_78, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_90)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_92 = local_t2p_l1318_7602cd944c_22
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("length")
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                        _stmt_stack[-1].append(value_97)
                        local_t2p_l1324_4e4b2a8f03_97 = value_97
                        _roots.scopes[-1].append(local_t2p_l1324_4e4b2a8f03_97)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_99 = local_t2p_l1324_4e4b2a8f03_97
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_100)
                    if value_101:
                        value_103 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("handleUnrepresentable")
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("handleUnrepresentable")
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_104, value_105, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_111 = local_t2p_l1311_97e8d11cca_3.get()
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l1312_27ee713011_4.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l1315_6d85839cc5_10.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l1314_037bf3f312_6.get()
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = "Symbol keys cannot be represented in JSON Schema"
                                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _roots.keep(_Vector([value_112, value_114, value_118, value_120, value_123], 5))
                                local_t2p_l1325_1b71715160_124 = _roots.bind(_Cell(value_124))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_126 = _roots.keep(local_t2p_l1325_1b71715160_124)
                            value_127 = value_126
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("handleUnrepresentable")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(True)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_108, value_110, value_128, value_129, value_130)
                        _stmt_stack[-1].append(value_131)
                        value_102 = value_131
                    else:
                        value_132 = local_t2p_l1324_4e4b2a8f03_97
                        value_102 = value_132
                    value_133 = _roots.keep(value_102)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_134)
                if value_135:
                    _stmt_stack.append([])
                    try:
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_136)
                        raise _Return(value_136)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_137 = local_t2p_l1315_6d85839cc5_10.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                        _stmt_stack[-1].append(value_139)
                        local_t2p_l1326_d8536add1b_139 = value_139
                        _roots.scopes[-1].append(local_t2p_l1326_d8536add1b_139)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_141 = "type"
                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                        local_t2p_l1327_535037eea0_142 = value_142
                        _roots.scopes[-1].append(local_t2p_l1327_535037eea0_142)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_144 = "object"
                            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                            local_t2p_l1328_df27689e03_145 = value_145
                            _roots.scopes[-1].append(local_t2p_l1328_df27689e03_145)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_147 = local_t2p_l1326_d8536add1b_139
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = local_t2p_l1327_535037eea0_142
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = local_t2p_l1328_df27689e03_145
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(True)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_148, value_150, value_152, value_153)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_155 = local_t2p_l1328_df27689e03_145
                        value_156 = value_155
                    value_157 = _roots.keep(value_156)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_158 = local_t2p_l1315_6d85839cc5_10.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159)
                        _stmt_stack[-1].append(value_160)
                        local_t2p_l1329_27b9b079a7_160 = value_160
                        _roots.scopes[-1].append(local_t2p_l1329_27b9b079a7_160)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_162 = "properties"
                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                        local_t2p_l1330_c9453930cf_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l1330_c9453930cf_163)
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
                                    value_165 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_165)
                                    local_t2p_l1331_4485f46601_165 = value_165
                                    _roots.scopes[-1].append(local_t2p_l1331_4485f46601_165)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_167 = local_t2p_l1331_4485f46601_165
                                value_168 = value_167
                            local_t2p_l1332_d3a753b02b_168 = value_168
                            _roots.scopes[-1].append(local_t2p_l1332_d3a753b02b_168)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_170 = local_t2p_l1329_27b9b079a7_160
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = local_t2p_l1330_c9453930cf_163
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = local_t2p_l1332_d3a753b02b_168
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(True)
                            _stmt_stack[-1].append(value_176)
                            value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_171, value_173, value_175, value_176)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_178 = local_t2p_l1332_d3a753b02b_168
                        value_179 = value_178
                    value_180 = _roots.keep(value_179)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_181 = _Cell("key")
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(False)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_181, value_182)
                        _stmt_stack[-1].append(value_183)
                        local_t2p_l1333_9295fcca58_183 = value_183
                        _roots.scopes[-1].append(local_t2p_l1333_9295fcca58_183)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_185 = local_t2p_l1317_65ba9e4b78_18.get()
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_188)
                        _stmt_stack[-1].append(value_189)
                        local_t2p_l1334_c303ee934b_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l1334_c303ee934b_189)
                    except (_Return, _Thrown) as _stmt_error:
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
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_191 = local_t2p_l1334_c303ee934b_189
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_192)
                                value_194 = value_193
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_194:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_195 = _Cell("key")
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _Cell(False)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_195, value_196)
                                        _stmt_stack[-1].append(value_197)
                                        local_t2p_l1335_3202cb875a_197 = _roots.bind(_Cell(value_197))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_199 = local_t2p_l1335_3202cb875a_197.get()
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = _Cell(value_199)
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = local_t2p_l1334_c303ee934b_189
                                        value_202 = _Cell(value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_202)
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = _Cell(value_203)
                                        _stmt_stack[-1].append(value_204)
                                        value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_200, value_204)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_206 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = _Cell("assignProp")
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _Cell("assignProp")
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_207, value_208, value_209)
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        def value_214():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_215 = local_t2p_l1315_6d85839cc5_10.get()
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = _Cell(value_215)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = _Cell(value_217)
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = _Cell("properties")
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_218, value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = _Cell(value_220)
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = local_t2p_l1335_3202cb875a_197.get()
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = _Cell(value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = _Cell(value_224)
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = _Cell(value_226)
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = _Cell("processSchema")
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = _Cell("processSchema")
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_227, value_228, value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = _Cell(value_230)
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = _Cell(value_232)
                                                    _stmt_stack[-1].append(value_233)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_234 = local_t2p_l1317_65ba9e4b78_18.get()
                                                            _stmt_stack[-1].append(value_234)
                                                            value_235 = _Cell(value_234)
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235)
                                                            _stmt_stack[-1].append(value_236)
                                                            value_237 = _Cell(value_236)
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = local_t2p_l1335_3202cb875a_197.get()
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = _Cell(value_238)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = _Cell(value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_237, value_241)
                                                            _stmt_stack[-1].append(value_242)
                                                            value_243 = _Cell(value_242)
                                                            _stmt_stack[-1].append(value_243)
                                                            value_244 = local_t2p_l1312_27ee713011_4.get()
                                                            _stmt_stack[-1].append(value_244)
                                                            value_245 = _Cell(value_244)
                                                            _stmt_stack[-1].append(value_245)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_246 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                    _stmt_stack[-1].append(value_246)
                                                                    local_t2p_l1336_2c2947d66e_246 = value_246
                                                                    _roots.scopes[-1].append(local_t2p_l1336_2c2947d66e_246)
                                                                with _roots.heap.statement_context:
                                                                    value_248 = local_t2p_l1336_2c2947d66e_246
                                                                    value_249 = _Cell(value_248)
                                                                    _stmt_stack[-1].append(value_249)
                                                                    value_250 = local_t2p_l1314_037bf3f312_6.get()
                                                                    _stmt_stack[-1].append(value_250)
                                                                    value_251 = _Cell(value_250)
                                                                    _stmt_stack[-1].append(value_251)
                                                                    value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_249, value_251)
                                                                with _roots.heap.statement_context:
                                                                    value_253 = local_t2p_l1336_2c2947d66e_246
                                                                    value_254 = _Cell(value_253)
                                                                    _stmt_stack[-1].append(value_254)
                                                                    value_255 = _Cell("path")
                                                                    _stmt_stack[-1].append(value_255)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_256 = _Vector([], 0)
                                                                            local_t2p_l1337_2c99b6794c_256 = _roots.bind(_Cell(value_256))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_258 = _roots.keep(local_t2p_l1337_2c99b6794c_256)
                                                                            value_259 = _Cell(value_258)
                                                                            _stmt_stack[-1].append(value_259)
                                                                            value_260 = local_t2p_l1314_037bf3f312_6.get()
                                                                            _stmt_stack[-1].append(value_260)
                                                                            value_261 = _Cell(value_260)
                                                                            _stmt_stack[-1].append(value_261)
                                                                            value_262 = _Cell("path")
                                                                            _stmt_stack[-1].append(value_262)
                                                                            value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_261, value_262)
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = _Cell(value_263)
                                                                            _stmt_stack[-1].append(value_264)
                                                                            value_265 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_259, value_264)
                                                                        with _roots.heap.statement_context:
                                                                            value_266 = local_t2p_l1337_2c99b6794c_256.get()
                                                                            _stmt_stack[-1].append(value_266)
                                                                            value_267 = "properties"
                                                                            value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                                                                            _stmt_stack[-1].append(value_268)
                                                                            value_269 = value_266.capacity
                                                                            try:
                                                                                value_266.cells.append(_Cell(value_268))
                                                                                value_270 = len(value_266.cells)
                                                                                value_266.capacity = value_269 if value_270 <= value_269 else max(value_270, max(1, value_269 * 2))
                                                                                if value_266.capacity != value_269:
                                                                                    value_266.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        with _roots.heap.statement_context:
                                                                            value_271 = local_t2p_l1337_2c99b6794c_256.get()
                                                                            _stmt_stack[-1].append(value_271)
                                                                            value_272 = local_t2p_l1335_3202cb875a_197.get()
                                                                            _stmt_stack[-1].append(value_272)
                                                                            value_273 = _Cell(value_272)
                                                                            _stmt_stack[-1].append(value_273)
                                                                            value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273)
                                                                            _stmt_stack[-1].append(value_274)
                                                                            value_275 = value_271.capacity
                                                                            try:
                                                                                value_271.cells.append(_Cell(value_274))
                                                                                value_276 = len(value_271.cells)
                                                                                value_271.capacity = value_275 if value_276 <= value_275 else max(value_276, max(1, value_275 * 2))
                                                                                if value_271.capacity != value_275:
                                                                                    value_271.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        value_277 = _roots.keep(local_t2p_l1337_2c99b6794c_256)
                                                                        value_278 = value_277
                                                                    value_279 = _Cell(value_278)
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_279)
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = _Cell(value_280)
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_254, value_255, value_281)
                                                                value_283 = local_t2p_l1336_2c2947d66e_246
                                                                value_284 = value_283
                                                            value_285 = _Cell(value_284)
                                                            _stmt_stack[-1].append(value_285)
                                                            value_286 = _roots.keep(_Vector([value_243, value_245, value_285], 3))
                                                            local_t2p_l1338_7ba322e636_286 = _roots.bind(_Cell(value_286))
                                                        value_288 = _roots.keep(local_t2p_l1338_7ba322e636_286)
                                                        value_289 = value_288
                                                    value_290 = _Cell(value_289)
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = _Cell("processSchema")
                                                    _stmt_stack[-1].append(value_291)
                                                    value_292 = _Cell(True)
                                                    _stmt_stack[-1].append(value_292)
                                                    value_293 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_231, value_233, value_290, value_291, value_292)
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = _Cell(value_293)
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = _roots.keep(_Vector([value_221, value_225, value_294], 3))
                                                    local_t2p_l1339_d829d05837_295 = _roots.bind(_Cell(value_295))
                                                value_297 = _roots.keep(local_t2p_l1339_d829d05837_295)
                                                value_298 = value_297
                                            return value_298
                                        value_299 = _roots.keep(value_214())
                                        value_300 = _Cell(value_299)
                                        _stmt_stack[-1].append(value_300)
                                        value_301 = _Cell("assignProp")
                                        _stmt_stack[-1].append(value_301)
                                        value_302 = _Cell(True)
                                        _stmt_stack[-1].append(value_302)
                                        value_303 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_211, value_213, value_300, value_301, value_302)
                                        _stmt_stack[-1].append(value_303)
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
            _stmt_stack.append([])
            try:
                value_304 = local_t2p_l1319_8e6c12d567_26.get()
                _stmt_stack[-1].append(value_304)
                value_305 = _Cell(value_304)
                _stmt_stack[-1].append(value_305)
                with _roots.heap.scope_context:
                    try:
                        value_306 = _Vector([], 0)
                        local_t2p_l1340_856eb1152f_306 = _roots.bind(_Cell(value_306))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_308 = _roots.keep(local_t2p_l1340_856eb1152f_306)
                    value_309 = value_308
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_305, value_312)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_314 = _Cell("Object")
                                _stmt_stack[-1].append(value_314)
                                value_315 = _Cell(True)
                                _stmt_stack[-1].append(value_315)
                                value_316 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_314, value_315)
                                _stmt_stack[-1].append(value_316)
                                local_t2p_l1341_bd7abc058d_316 = value_316
                                _roots.scopes[-1].append(local_t2p_l1341_bd7abc058d_316)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_318 = local_t2p_l1341_bd7abc058d_316
                                value_319 = _Cell(value_318)
                                _stmt_stack[-1].append(value_319)
                                value_320 = "keys"
                                value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
                                _stmt_stack[-1].append(value_321)
                                value_322 = _Cell(value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_319, value_322)
                                _stmt_stack[-1].append(value_323)
                                local_t2p_l1342_ce08cb95c6_323 = value_323
                                _roots.scopes[-1].append(local_t2p_l1342_ce08cb95c6_323)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_325 = local_t2p_l1341_bd7abc058d_316
                                value_326 = _Cell(value_325)
                                _stmt_stack[-1].append(value_326)
                                value_327 = local_t2p_l1342_ce08cb95c6_323
                                value_328 = _Cell(value_327)
                                _stmt_stack[-1].append(value_328)
                                value_329 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_326, value_328)
                                _stmt_stack[-1].append(value_329)
                                local_t2p_l1343_5f626a2bcc_329 = value_329
                                _roots.scopes[-1].append(local_t2p_l1343_5f626a2bcc_329)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_331 = local_t2p_l1343_5f626a2bcc_329
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            value_333 = local_t2p_l1341_bd7abc058d_316
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = local_t2p_l1342_ce08cb95c6_323
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_337 = local_t2p_l1317_65ba9e4b78_18.get()
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell(value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _roots.keep(_Vector([value_340], 1))
                                    local_t2p_l1344_a1f778db97_341 = _roots.bind(_Cell(value_341))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_343 = _roots.keep(local_t2p_l1344_a1f778db97_341)
                                value_344 = value_343
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_332, value_334, value_336, value_345)
                            _stmt_stack[-1].append(value_346)
                            value_347 = value_346
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_348)
                        _stmt_stack[-1].append(value_349)
                        local_t2p_l1345_5857ac74f1_349 = _roots.bind(_Cell(value_349))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_351 = local_t2p_l1345_5857ac74f1_349.get()
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell(0.0)
                        _stmt_stack[-1].append(value_353)
                        value_354 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_352, value_353)
                        local_t2p_l1346_ad29a86e6d_354 = value_354
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_356 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_358 = local_t2p_l1346_ad29a86e6d_354
                                            value_359 = value_358 >= 0.0
                                            value_360 = value_359
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_360:
                                            break
                                        try:
                                            def value_361():
                                                nonlocal local_t2p_l1346_ad29a86e6d_354
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_362 = local_t2p_l1345_5857ac74f1_349.get()
                                                        _stmt_stack[-1].append(value_362)
                                                        value_363 = _Cell(value_362)
                                                        _stmt_stack[-1].append(value_363)
                                                        value_364 = local_t2p_l1346_ad29a86e6d_354
                                                        value_365 = _Cell(value_364)
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_363, value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = _Cell(value_366)
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_367)
                                                        local_t2p_l1347_9a48aa4f2f_368 = value_368
                                                    with _roots.heap.statement_context:
                                                        value_370 = _Cell("field")
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = _Cell(False)
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_370, value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                        local_t2p_l1348_742556e8e3_372 = value_372
                                                        _roots.scopes[-1].append(local_t2p_l1348_742556e8e3_372)
                                                    with _roots.heap.statement_context:
                                                        value_374 = local_t2p_l1348_742556e8e3_372
                                                        value_375 = _Cell(value_374)
                                                        _stmt_stack[-1].append(value_375)
                                                        value_376 = local_t2p_l1316_94b83c0777_14.get()
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = _Cell(value_376)
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377)
                                                        _stmt_stack[-1].append(value_378)
                                                        value_379 = _Cell(value_378)
                                                        _stmt_stack[-1].append(value_379)
                                                        value_380 = _Cell("shape")
                                                        _stmt_stack[-1].append(value_380)
                                                        value_381 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_379, value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = _Cell(value_381)
                                                        _stmt_stack[-1].append(value_382)
                                                        value_383 = local_t2p_l1347_9a48aa4f2f_368
                                                        value_384 = value_383
                                                        value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_384,))
                                                        _stmt_stack[-1].append(value_385)
                                                        value_386 = _Cell(value_385)
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_382, value_386)
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_375, value_388)
                                                    with _roots.heap.statement_context:
                                                        value_390 = local_t2p_l1312_27ee713011_4.get()
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = _Cell(value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        value_392 = _Cell("io")
                                                        _stmt_stack[-1].append(value_392)
                                                        value_393 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_391, value_392)
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = _Cell(value_393)
                                                        _stmt_stack[-1].append(value_394)
                                                        value_395 = "input"
                                                        value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_395,))
                                                        _stmt_stack[-1].append(value_396)
                                                        value_397 = _Cell(value_396)
                                                        _stmt_stack[-1].append(value_397)
                                                        value_398 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_394, value_397)
                                                        value_399 = value_398
                                                        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_399,))
                                                        _stmt_stack[-1].append(value_400)
                                                        value_401 = _Cell(value_400)
                                                        _stmt_stack[-1].append(value_401)
                                                        value_402 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_401)
                                                        if value_402:
                                                            value_404 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:15374")
                                                            _stmt_stack[-1].append(value_404)
                                                            value_405 = _Cell("inputOptin")
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = _Cell("function inputOptin(schema) {\n    const def = schema._zod.def;\n    if (def.type === \"pipe\" && def.in._zod.traits.has(\"$ZodTransform\")) {\n        return inputOptin(def.out);\n    }\n    if (def.type === \"catch\") {\n        return inputOptin(def.innerType);\n    }\n    return schema._zod.optin;\n}")
                                                            _stmt_stack[-1].append(value_407)
                                                            value_408 = _Cell(True)
                                                            _stmt_stack[-1].append(value_408)
                                                            value_409 = _Cell(True)
                                                            _stmt_stack[-1].append(value_409)
                                                            def value_410():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_410()
                                                                return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_bd6fe2e23d), (state, ))
                                                            value_411 = _roots.keep(value_410())
                                                            value_412 = _Cell(value_411)
                                                            _stmt_stack[-1].append(value_412)
                                                            value_413 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_404, value_405, value_406, value_407, value_408, value_409, value_412)
                                                            _stmt_stack[-1].append(value_413)
                                                            value_414 = _Cell(value_413)
                                                            _stmt_stack[-1].append(value_414)
                                                            value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_415)
                                                            value_416 = _Cell(value_415)
                                                            _stmt_stack[-1].append(value_416)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_417 = local_t2p_l1348_742556e8e3_372
                                                                    value_418 = _Cell(value_417)
                                                                    _stmt_stack[-1].append(value_418)
                                                                    value_419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_418)
                                                                    _stmt_stack[-1].append(value_419)
                                                                    value_420 = _Cell(value_419)
                                                                    _stmt_stack[-1].append(value_420)
                                                                    value_421 = _roots.keep(_Vector([value_420], 1))
                                                                    local_t2p_l1349_ff749b0420_421 = _roots.bind(_Cell(value_421))
                                                                value_423 = _roots.keep(local_t2p_l1349_ff749b0420_421)
                                                                value_424 = value_423
                                                            value_425 = _Cell(value_424)
                                                            _stmt_stack[-1].append(value_425)
                                                            value_426 = _Cell("inputOptin")
                                                            _stmt_stack[-1].append(value_426)
                                                            value_427 = _Cell(True)
                                                            _stmt_stack[-1].append(value_427)
                                                            value_428 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_414, value_416, value_425, value_426, value_427)
                                                            _stmt_stack[-1].append(value_428)
                                                            value_429 = _Cell(value_428)
                                                            _stmt_stack[-1].append(value_429)
                                                            value_430 = _Cell("undefined")
                                                            _stmt_stack[-1].append(value_430)
                                                            value_431 = _Cell(True)
                                                            _stmt_stack[-1].append(value_431)
                                                            value_432 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_430, value_431)
                                                            _stmt_stack[-1].append(value_432)
                                                            value_433 = _Cell(value_432)
                                                            _stmt_stack[-1].append(value_433)
                                                            value_434 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_429, value_433)
                                                            value_435 = value_434
                                                            value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_435,))
                                                            _stmt_stack[-1].append(value_436)
                                                            value_403 = value_436
                                                        else:
                                                            value_437 = local_t2p_l1348_742556e8e3_372
                                                            value_438 = _Cell(value_437)
                                                            _stmt_stack[-1].append(value_438)
                                                            value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438)
                                                            _stmt_stack[-1].append(value_439)
                                                            value_440 = _Cell(value_439)
                                                            _stmt_stack[-1].append(value_440)
                                                            value_441 = _Cell("_zod")
                                                            _stmt_stack[-1].append(value_441)
                                                            value_442 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_440, value_441)
                                                            _stmt_stack[-1].append(value_442)
                                                            value_443 = _Cell(value_442)
                                                            _stmt_stack[-1].append(value_443)
                                                            value_444 = _Cell("optout")
                                                            _stmt_stack[-1].append(value_444)
                                                            value_445 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_443, value_444)
                                                            _stmt_stack[-1].append(value_445)
                                                            value_446 = _Cell(value_445)
                                                            _stmt_stack[-1].append(value_446)
                                                            value_447 = _Cell("undefined")
                                                            _stmt_stack[-1].append(value_447)
                                                            value_448 = _Cell(True)
                                                            _stmt_stack[-1].append(value_448)
                                                            value_449 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_447, value_448)
                                                            _stmt_stack[-1].append(value_449)
                                                            value_450 = _Cell(value_449)
                                                            _stmt_stack[-1].append(value_450)
                                                            value_451 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_446, value_450)
                                                            value_452 = value_451
                                                            value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_452,))
                                                            _stmt_stack[-1].append(value_453)
                                                            value_403 = value_453
                                                        value_454 = _Cell(value_403)
                                                        _stmt_stack[-1].append(value_454)
                                                        value_455 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_454)
                                                        if value_455:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_456 = local_t2p_l1319_8e6c12d567_26.get()
                                                                        _stmt_stack[-1].append(value_456)
                                                                        value_457 = _Cell(value_456)
                                                                        _stmt_stack[-1].append(value_457)
                                                                        value_458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_457)
                                                                        _stmt_stack[-1].append(value_458)
                                                                        local_t2p_l1350_ddfdc68450_458 = value_458
                                                                        _roots.scopes[-1].append(local_t2p_l1350_ddfdc68450_458)
                                                                    with _roots.heap.statement_context:
                                                                        value_460 = local_t2p_l1350_ddfdc68450_458
                                                                        value_461 = _Cell(value_460)
                                                                        _stmt_stack[-1].append(value_461)
                                                                        value_462 = "push"
                                                                        value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_462,))
                                                                        _stmt_stack[-1].append(value_463)
                                                                        value_464 = _Cell(value_463)
                                                                        _stmt_stack[-1].append(value_464)
                                                                        value_465 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_461, value_464)
                                                                        _stmt_stack[-1].append(value_465)
                                                                        local_t2p_l1351_23c3010850_465 = value_465
                                                                        _roots.scopes[-1].append(local_t2p_l1351_23c3010850_465)
                                                                    with _roots.heap.statement_context:
                                                                        value_467 = local_t2p_l1350_ddfdc68450_458
                                                                        value_468 = _Cell(value_467)
                                                                        _stmt_stack[-1].append(value_468)
                                                                        value_469 = local_t2p_l1351_23c3010850_465
                                                                        value_470 = _Cell(value_469)
                                                                        _stmt_stack[-1].append(value_470)
                                                                        value_471 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_468, value_470)
                                                                        _stmt_stack[-1].append(value_471)
                                                                        local_t2p_l1352_e7558644dc_471 = value_471
                                                                        _roots.scopes[-1].append(local_t2p_l1352_e7558644dc_471)
                                                                    value_473 = local_t2p_l1352_e7558644dc_471
                                                                    value_474 = _Cell(value_473)
                                                                    _stmt_stack[-1].append(value_474)
                                                                    value_475 = local_t2p_l1350_ddfdc68450_458
                                                                    value_476 = _Cell(value_475)
                                                                    _stmt_stack[-1].append(value_476)
                                                                    value_477 = local_t2p_l1351_23c3010850_465
                                                                    value_478 = _Cell(value_477)
                                                                    _stmt_stack[-1].append(value_478)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_479 = local_t2p_l1347_9a48aa4f2f_368
                                                                            value_480 = value_479
                                                                            value_481 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_480,))
                                                                            value_482 = _Cell(value_481)
                                                                            value_483 = _Vector([value_482], 1)
                                                                            local_t2p_l1353_bd557e7b70_483 = _roots.bind(_Cell(value_483))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_485 = _roots.keep(local_t2p_l1353_bd557e7b70_483)
                                                                        value_486 = value_485
                                                                    value_487 = _Cell(value_486)
                                                                    _stmt_stack[-1].append(value_487)
                                                                    value_488 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_474, value_476, value_478, value_487)
                                                                    _stmt_stack[-1].append(value_488)
                                                                    value_489 = value_488
                                                        else:
                                                            pass
                                            value_361()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_490():
                                                nonlocal local_t2p_l1346_ad29a86e6d_354
                                                _stmt_stack.append([])
                                                try:
                                                    value_491 = local_t2p_l1345_5857ac74f1_349.get()
                                                    _stmt_stack[-1].append(value_491)
                                                    value_492 = _Cell(value_491)
                                                    _stmt_stack[-1].append(value_492)
                                                    value_493 = local_t2p_l1346_ad29a86e6d_354
                                                    value_494 = value_493 + 1.0
                                                    value_495 = _Cell(value_494)
                                                    _stmt_stack[-1].append(value_495)
                                                    value_496 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_492, value_495)
                                                    local_t2p_l1346_ad29a86e6d_354 = value_496
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_490()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_357:
                                if value_357.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1354_a2d2b0bb8e_496 = _roots.bind(_Cell(value_357.value))
                                        with _roots.heap.statement_context:
                                            value_498 = None
                                            try:
                                                try:
                                                    def value_500():
                                                        nonlocal local_t2p_l1346_ad29a86e6d_354
                                                        with _roots.heap.statement_context:
                                                            value_501 = local_t2p_l1345_5857ac74f1_349.get()
                                                            _stmt_stack[-1].append(value_501)
                                                            value_502 = _Cell(value_501)
                                                            _stmt_stack[-1].append(value_502)
                                                            value_503 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_502)
                                                    value_500()
                                                except _Thrown as value_499:
                                                    if value_499.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1355_cc238665f7_503 = _roots.bind(_Cell(value_499.value))
                                                    else:
                                                        raise
                                            except BaseException as value_499:
                                                value_498 = value_499
                                            if not isinstance(value_498, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_498):
                                                        pass
                                                except BaseException as value_499:
                                                    value_498 = value_499
                                            if value_498 is not None:
                                                raise value_498
                                        _stmt_stack.append([])
                                        try:
                                            value_505 = local_t2p_l1354_a2d2b0bb8e_496.get()
                                            _stmt_stack[-1].append(value_505)
                                            raise _Thrown("_exception_e18b50ad06c684", value_505, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_357:
                            value_356 = value_357
                        if not isinstance(value_356, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_356):
                                    _stmt_stack.append([])
                                    try:
                                        value_506 = local_t2p_l1345_5857ac74f1_349.get()
                                        _stmt_stack[-1].append(value_506)
                                        value_507 = _Cell(value_506)
                                        _stmt_stack[-1].append(value_507)
                                        value_508 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_507)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_357:
                                value_356 = value_357
                        if value_356 is not None:
                            raise value_356
            _stmt_stack.append([])
            try:
                value_509 = local_t2p_l1319_8e6c12d567_26.get()
                _stmt_stack[-1].append(value_509)
                value_510 = _Cell(value_509)
                _stmt_stack[-1].append(value_510)
                value_511 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_510)
                _stmt_stack[-1].append(value_511)
                value_512 = _Cell(value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell("length")
                _stmt_stack[-1].append(value_513)
                value_514 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_512, value_513)
                _stmt_stack[-1].append(value_514)
                value_515 = _Cell(value_514)
                _stmt_stack[-1].append(value_515)
                value_516 = 0.0
                value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_516,))
                _stmt_stack[-1].append(value_517)
                value_518 = _Cell(value_517)
                _stmt_stack[-1].append(value_518)
                value_519 = _Cell("Gt")
                _stmt_stack[-1].append(value_519)
                value_520 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_515, value_518, value_519)
                value_521 = value_520
                value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_521,))
                _stmt_stack[-1].append(value_522)
                value_523 = _Cell(value_522)
                _stmt_stack[-1].append(value_523)
                value_524 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_523)
                if value_524:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_525 = local_t2p_l1315_6d85839cc5_10.get()
                                _stmt_stack[-1].append(value_525)
                                value_526 = _Cell(value_525)
                                _stmt_stack[-1].append(value_526)
                                value_527 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_526)
                                _stmt_stack[-1].append(value_527)
                                local_t2p_l1356_f950d85c5f_527 = value_527
                                _roots.scopes[-1].append(local_t2p_l1356_f950d85c5f_527)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_529 = "required"
                                value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_529,))
                                local_t2p_l1357_64ca0be185_530 = value_530
                                _roots.scopes[-1].append(local_t2p_l1357_64ca0be185_530)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_532 = local_t2p_l1319_8e6c12d567_26.get()
                                    _stmt_stack[-1].append(value_532)
                                    value_533 = _Cell(value_532)
                                    _stmt_stack[-1].append(value_533)
                                    value_534 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_533)
                                    _stmt_stack[-1].append(value_534)
                                    local_t2p_l1358_38189c236d_534 = value_534
                                    _roots.scopes[-1].append(local_t2p_l1358_38189c236d_534)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_536 = local_t2p_l1356_f950d85c5f_527
                                    value_537 = _Cell(value_536)
                                    _stmt_stack[-1].append(value_537)
                                    value_538 = local_t2p_l1357_64ca0be185_530
                                    value_539 = _Cell(value_538)
                                    _stmt_stack[-1].append(value_539)
                                    value_540 = local_t2p_l1358_38189c236d_534
                                    value_541 = _Cell(value_540)
                                    _stmt_stack[-1].append(value_541)
                                    value_542 = _Cell(True)
                                    _stmt_stack[-1].append(value_542)
                                    value_543 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_537, value_539, value_541, value_542)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_544 = local_t2p_l1358_38189c236d_534
                                value_545 = value_544
                            value_546 = _roots.keep(value_545)
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l1359_dba9e304f4_546 = True
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    value_548 = local_t2p_l1359_dba9e304f4_546
                    if value_548:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_549 = local_t2p_l1316_94b83c0777_14.get()
                                    _stmt_stack[-1].append(value_549)
                                    value_550 = _Cell(value_549)
                                    _stmt_stack[-1].append(value_550)
                                    value_551 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_550)
                                    _stmt_stack[-1].append(value_551)
                                    value_552 = _Cell(value_551)
                                    _stmt_stack[-1].append(value_552)
                                    value_553 = _Cell("catchall")
                                    _stmt_stack[-1].append(value_553)
                                    value_554 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_552, value_553)
                                    _stmt_stack[-1].append(value_554)
                                    local_t2p_l1360_d60e91241d_554 = value_554
                                    _roots.scopes[-1].append(local_t2p_l1360_d60e91241d_554)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_556 = local_t2p_l1360_d60e91241d_554
                                value_557 = value_556.tag
                                value_558 = value_557 == 0
                                value_559 = value_558
                                if not value_558:
                                    value_560 = local_t2p_l1360_d60e91241d_554
                                    value_561 = value_560.tag
                                    value_562 = value_561 == 1
                                    value_559 = value_562
                                if value_559:
                                    value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_564)
                                    value_563 = value_564
                                else:
                                    value_565 = local_t2p_l1360_d60e91241d_554
                                    value_566 = _Cell(value_565)
                                    _stmt_stack[-1].append(value_566)
                                    value_567 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_567)
                                    value_568 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_566, value_567)
                                    _stmt_stack[-1].append(value_568)
                                    value_569 = _Cell(value_568)
                                    _stmt_stack[-1].append(value_569)
                                    value_570 = _Cell("def")
                                    _stmt_stack[-1].append(value_570)
                                    value_571 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_569, value_570)
                                    _stmt_stack[-1].append(value_571)
                                    value_572 = _Cell(value_571)
                                    _stmt_stack[-1].append(value_572)
                                    value_573 = _Cell("type")
                                    _stmt_stack[-1].append(value_573)
                                    value_574 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_572, value_573)
                                    _stmt_stack[-1].append(value_574)
                                    value_563 = value_574
                                value_575 = _roots.keep(value_563)
                            value_576 = _Cell(value_575)
                            _stmt_stack[-1].append(value_576)
                            value_577 = "never"
                            value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_577,))
                            _stmt_stack[-1].append(value_578)
                            value_579 = _Cell(value_578)
                            _stmt_stack[-1].append(value_579)
                            value_580 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_576, value_579)
                            value_581 = value_580
                            value_582 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_581,))
                            _stmt_stack[-1].append(value_582)
                            value_583 = _Cell(value_582)
                            _stmt_stack[-1].append(value_583)
                            value_584 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_583)
                            if value_584:
                                try:
                                    local_t2p_l1359_dba9e304f4_546 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_585 = local_t2p_l1315_6d85839cc5_10.get()
                                            _stmt_stack[-1].append(value_585)
                                            value_586 = _Cell(value_585)
                                            _stmt_stack[-1].append(value_586)
                                            value_587 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_586)
                                            _stmt_stack[-1].append(value_587)
                                            local_t2p_l1361_81e2d0bbaa_587 = _roots.bind(_Cell(value_587))
                                        try:
                                            value_589 = "additionalProperties"
                                            value_590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_589,))
                                            local_t2p_l1362_19ec6714a5_590 = _roots.bind(_Cell(value_590))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_592():
                                            nonlocal local_t2p_l1359_dba9e304f4_546
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_593 = False
                                                    value_594 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_593,))
                                                    local_t2p_l1363_a1cdd80621_594 = value_594
                                                    _roots.scopes[-1].append(local_t2p_l1363_a1cdd80621_594)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_596 = local_t2p_l1361_81e2d0bbaa_587.get()
                                                    _stmt_stack[-1].append(value_596)
                                                    value_597 = _Cell(value_596)
                                                    _stmt_stack[-1].append(value_597)
                                                    value_598 = local_t2p_l1362_19ec6714a5_590.get()
                                                    _stmt_stack[-1].append(value_598)
                                                    value_599 = _Cell(value_598)
                                                    _stmt_stack[-1].append(value_599)
                                                    value_600 = local_t2p_l1363_a1cdd80621_594
                                                    value_601 = _Cell(value_600)
                                                    _stmt_stack[-1].append(value_601)
                                                    value_602 = _Cell(True)
                                                    _stmt_stack[-1].append(value_602)
                                                    value_603 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_597, value_599, value_601, value_602)
                                                value_604 = local_t2p_l1363_a1cdd80621_594
                                                value_605 = value_604
                                            return value_605
                                        value_606 = _roots.keep(value_592())
                                        value_607 = value_606
                                except (_Return, _Thrown) as _stmt_error:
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
                    value_608 = local_t2p_l1359_dba9e304f4_546
                    if value_608:
                        with _roots.heap.statement_context:
                            value_609 = local_t2p_l1316_94b83c0777_14.get()
                            _stmt_stack[-1].append(value_609)
                            value_610 = _Cell(value_609)
                            _stmt_stack[-1].append(value_610)
                            value_611 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_610)
                            _stmt_stack[-1].append(value_611)
                            value_612 = _Cell(value_611)
                            _stmt_stack[-1].append(value_612)
                            value_613 = _Cell("catchall")
                            _stmt_stack[-1].append(value_613)
                            value_614 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_612, value_613)
                            _stmt_stack[-1].append(value_614)
                            value_615 = _Cell(value_614)
                            _stmt_stack[-1].append(value_615)
                            value_616 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_615)
                            value_617 = not (value_616)
                            value_618 = value_617
                            value_619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_618,))
                            _stmt_stack[-1].append(value_619)
                            value_620 = _Cell(value_619)
                            _stmt_stack[-1].append(value_620)
                            value_621 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_620)
                            if value_621:
                                try:
                                    local_t2p_l1359_dba9e304f4_546 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_622 = local_t2p_l1312_27ee713011_4.get()
                                    _stmt_stack[-1].append(value_622)
                                    value_623 = _Cell(value_622)
                                    _stmt_stack[-1].append(value_623)
                                    value_624 = _Cell("io")
                                    _stmt_stack[-1].append(value_624)
                                    value_625 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_623, value_624)
                                    _stmt_stack[-1].append(value_625)
                                    value_626 = _Cell(value_625)
                                    _stmt_stack[-1].append(value_626)
                                    value_627 = "output"
                                    value_628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_627,))
                                    _stmt_stack[-1].append(value_628)
                                    value_629 = _Cell(value_628)
                                    _stmt_stack[-1].append(value_629)
                                    value_630 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_626, value_629)
                                    value_631 = value_630
                                    value_632 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_631,))
                                    _stmt_stack[-1].append(value_632)
                                    value_633 = _Cell(value_632)
                                    _stmt_stack[-1].append(value_633)
                                    value_634 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_633)
                                    if value_634:
                                        def value_635():
                                            nonlocal local_t2p_l1359_dba9e304f4_546
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_636 = local_t2p_l1315_6d85839cc5_10.get()
                                                        _stmt_stack[-1].append(value_636)
                                                        value_637 = _Cell(value_636)
                                                        _stmt_stack[-1].append(value_637)
                                                        value_638 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_637)
                                                        _stmt_stack[-1].append(value_638)
                                                        local_t2p_l1364_02d590daf2_638 = value_638
                                                        _roots.scopes[-1].append(local_t2p_l1364_02d590daf2_638)
                                                    try:
                                                        value_640 = "additionalProperties"
                                                        value_641 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_640,))
                                                        local_t2p_l1365_b7974e2deb_641 = value_641
                                                        _roots.scopes[-1].append(local_t2p_l1365_b7974e2deb_641)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_643 = False
                                                            value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_643,))
                                                            local_t2p_l1366_2ccc6e7158_644 = value_644
                                                            _roots.scopes[-1].append(local_t2p_l1366_2ccc6e7158_644)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_646 = local_t2p_l1364_02d590daf2_638
                                                            value_647 = _Cell(value_646)
                                                            _stmt_stack[-1].append(value_647)
                                                            value_648 = local_t2p_l1365_b7974e2deb_641
                                                            value_649 = _Cell(value_648)
                                                            _stmt_stack[-1].append(value_649)
                                                            value_650 = local_t2p_l1366_2ccc6e7158_644
                                                            value_651 = _Cell(value_650)
                                                            _stmt_stack[-1].append(value_651)
                                                            value_652 = _Cell(True)
                                                            _stmt_stack[-1].append(value_652)
                                                            value_653 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_647, value_649, value_651, value_652)
                                                        value_654 = local_t2p_l1366_2ccc6e7158_644
                                                        value_655 = value_654
                                                    value_656 = _roots.keep(value_655)
                                        value_635()
                                    else:
                                        pass
                            else:
                                pass
                    else:
                        pass
                with _roots.heap.statement_context:
                    value_657 = local_t2p_l1359_dba9e304f4_546
                    if value_657:
                        with _roots.heap.statement_context:
                            value_658 = local_t2p_l1316_94b83c0777_14.get()
                            _stmt_stack[-1].append(value_658)
                            value_659 = _Cell(value_658)
                            _stmt_stack[-1].append(value_659)
                            value_660 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_659)
                            _stmt_stack[-1].append(value_660)
                            value_661 = _Cell(value_660)
                            _stmt_stack[-1].append(value_661)
                            value_662 = _Cell("catchall")
                            _stmt_stack[-1].append(value_662)
                            value_663 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_661, value_662)
                            _stmt_stack[-1].append(value_663)
                            value_664 = _Cell(value_663)
                            _stmt_stack[-1].append(value_664)
                            value_665 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_664)
                            if value_665:
                                try:
                                    local_t2p_l1359_dba9e304f4_546 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_666 = local_t2p_l1315_6d85839cc5_10.get()
                                            _stmt_stack[-1].append(value_666)
                                            value_667 = _Cell(value_666)
                                            _stmt_stack[-1].append(value_667)
                                            value_668 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_667)
                                            _stmt_stack[-1].append(value_668)
                                            local_t2p_l1367_ce48224e42_668 = _roots.bind(_Cell(value_668))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_670 = "additionalProperties"
                                            value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_670,))
                                            local_t2p_l1368_9f37d3b063_671 = _roots.bind(_Cell(value_671))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_673():
                                            nonlocal local_t2p_l1359_dba9e304f4_546
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_674 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                                    _stmt_stack[-1].append(value_674)
                                                    value_675 = _Cell(value_674)
                                                    _stmt_stack[-1].append(value_675)
                                                    value_676 = _Cell("processSchema")
                                                    _stmt_stack[-1].append(value_676)
                                                    value_677 = _Cell("processSchema")
                                                    _stmt_stack[-1].append(value_677)
                                                    value_678 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_675, value_676, value_677)
                                                    _stmt_stack[-1].append(value_678)
                                                    value_679 = _Cell(value_678)
                                                    _stmt_stack[-1].append(value_679)
                                                    value_680 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_680)
                                                    value_681 = _Cell(value_680)
                                                    _stmt_stack[-1].append(value_681)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_682 = local_t2p_l1316_94b83c0777_14.get()
                                                            _stmt_stack[-1].append(value_682)
                                                            value_683 = _Cell(value_682)
                                                            _stmt_stack[-1].append(value_683)
                                                            value_684 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_683)
                                                            _stmt_stack[-1].append(value_684)
                                                            value_685 = _Cell(value_684)
                                                            _stmt_stack[-1].append(value_685)
                                                            value_686 = _Cell("catchall")
                                                            _stmt_stack[-1].append(value_686)
                                                            value_687 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_685, value_686)
                                                            _stmt_stack[-1].append(value_687)
                                                            value_688 = _Cell(value_687)
                                                            _stmt_stack[-1].append(value_688)
                                                            value_689 = local_t2p_l1312_27ee713011_4.get()
                                                            _stmt_stack[-1].append(value_689)
                                                            value_690 = _Cell(value_689)
                                                            _stmt_stack[-1].append(value_690)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_691 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                    _stmt_stack[-1].append(value_691)
                                                                    local_t2p_l1369_e6ab000651_691 = value_691
                                                                    _roots.scopes[-1].append(local_t2p_l1369_e6ab000651_691)
                                                                with _roots.heap.statement_context:
                                                                    value_693 = local_t2p_l1369_e6ab000651_691
                                                                    value_694 = _Cell(value_693)
                                                                    _stmt_stack[-1].append(value_694)
                                                                    value_695 = local_t2p_l1314_037bf3f312_6.get()
                                                                    _stmt_stack[-1].append(value_695)
                                                                    value_696 = _Cell(value_695)
                                                                    _stmt_stack[-1].append(value_696)
                                                                    value_697 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_694, value_696)
                                                                with _roots.heap.statement_context:
                                                                    value_698 = local_t2p_l1369_e6ab000651_691
                                                                    value_699 = _Cell(value_698)
                                                                    _stmt_stack[-1].append(value_699)
                                                                    value_700 = _Cell("path")
                                                                    _stmt_stack[-1].append(value_700)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_701 = _Vector([], 0)
                                                                            local_t2p_l1370_e51ccdc48c_701 = _roots.bind(_Cell(value_701))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_703 = _roots.keep(local_t2p_l1370_e51ccdc48c_701)
                                                                            value_704 = _Cell(value_703)
                                                                            _stmt_stack[-1].append(value_704)
                                                                            value_705 = local_t2p_l1314_037bf3f312_6.get()
                                                                            _stmt_stack[-1].append(value_705)
                                                                            value_706 = _Cell(value_705)
                                                                            _stmt_stack[-1].append(value_706)
                                                                            value_707 = _Cell("path")
                                                                            _stmt_stack[-1].append(value_707)
                                                                            value_708 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_706, value_707)
                                                                            _stmt_stack[-1].append(value_708)
                                                                            value_709 = _Cell(value_708)
                                                                            _stmt_stack[-1].append(value_709)
                                                                            value_710 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_704, value_709)
                                                                        with _roots.heap.statement_context:
                                                                            value_711 = local_t2p_l1370_e51ccdc48c_701.get()
                                                                            _stmt_stack[-1].append(value_711)
                                                                            value_712 = "additionalProperties"
                                                                            value_713 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_712,))
                                                                            _stmt_stack[-1].append(value_713)
                                                                            value_714 = value_711.capacity
                                                                            try:
                                                                                value_711.cells.append(_Cell(value_713))
                                                                                value_715 = len(value_711.cells)
                                                                                value_711.capacity = value_714 if value_715 <= value_714 else max(value_715, max(1, value_714 * 2))
                                                                                if value_711.capacity != value_714:
                                                                                    value_711.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        value_716 = _roots.keep(local_t2p_l1370_e51ccdc48c_701)
                                                                        value_717 = value_716
                                                                    value_718 = _Cell(value_717)
                                                                    _stmt_stack[-1].append(value_718)
                                                                    value_719 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_718)
                                                                    _stmt_stack[-1].append(value_719)
                                                                    value_720 = _Cell(value_719)
                                                                    _stmt_stack[-1].append(value_720)
                                                                    value_721 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_699, value_700, value_720)
                                                                value_722 = local_t2p_l1369_e6ab000651_691
                                                                value_723 = value_722
                                                            value_724 = _Cell(value_723)
                                                            _stmt_stack[-1].append(value_724)
                                                            value_725 = _roots.keep(_Vector([value_688, value_690, value_724], 3))
                                                            local_t2p_l1371_3aa010e72e_725 = _roots.bind(_Cell(value_725))
                                                        value_727 = _roots.keep(local_t2p_l1371_3aa010e72e_725)
                                                        value_728 = value_727
                                                    value_729 = _Cell(value_728)
                                                    _stmt_stack[-1].append(value_729)
                                                    value_730 = _Cell("processSchema")
                                                    _stmt_stack[-1].append(value_730)
                                                    value_731 = _Cell(True)
                                                    _stmt_stack[-1].append(value_731)
                                                    value_732 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_679, value_681, value_729, value_730, value_731)
                                                    _stmt_stack[-1].append(value_732)
                                                    local_t2p_l1372_b4130465be_732 = value_732
                                                    _roots.scopes[-1].append(local_t2p_l1372_b4130465be_732)
                                                _stmt_stack.append([])
                                                try:
                                                    value_734 = local_t2p_l1367_ce48224e42_668.get()
                                                    _stmt_stack[-1].append(value_734)
                                                    value_735 = _Cell(value_734)
                                                    _stmt_stack[-1].append(value_735)
                                                    value_736 = local_t2p_l1368_9f37d3b063_671.get()
                                                    _stmt_stack[-1].append(value_736)
                                                    value_737 = _Cell(value_736)
                                                    _stmt_stack[-1].append(value_737)
                                                    value_738 = local_t2p_l1372_b4130465be_732
                                                    value_739 = _Cell(value_738)
                                                    _stmt_stack[-1].append(value_739)
                                                    value_740 = _Cell(True)
                                                    _stmt_stack[-1].append(value_740)
                                                    value_741 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_735, value_737, value_739, value_740)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_742 = local_t2p_l1372_b4130465be_732
                                                value_743 = value_742
                                            return value_743
                                        value_744 = _roots.keep(value_673())
                                        value_745 = value_744
                            else:
                                pass
                    else:
                        pass
            _stmt_stack.append([])
            try:
                value_746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_746)
                raise _Return(value_746)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a121222456 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a121222456(state, local_t2p_l1377_36a11e78b3_0, local_t2p_l1378_074fdf6454_1, local_t2p_l1379_4a04cc4616_2, local_t2p_l1380_0cf11bbdad_3, local_t2p_l1381_01a430b33d_4, local_t2p_l1382_39d7107cdb_5, local_t2p_l1383_af411e62a2_6, local_t2p_l1384_fdd4fd397e_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a121222456"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a121222456, unit_1cd8e40752bf, unit_232313f05355, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a121222456:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a121222456 = True
    with state._heap.frame(state, (local_t2p_l1377_36a11e78b3_0, local_t2p_l1378_074fdf6454_1, local_t2p_l1379_4a04cc4616_2, local_t2p_l1380_0cf11bbdad_3, local_t2p_l1381_01a430b33d_4, local_t2p_l1382_39d7107cdb_5, local_t2p_l1383_af411e62a2_6, local_t2p_l1384_fdd4fd397e_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("processSchema")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("processSchema")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1383_af411e62a2_6.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1377_36a11e78b3_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l1385_7ba36f6e3a_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l1385_7ba36f6e3a_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l1385_7ba36f6e3a_21
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l1378_074fdf6454_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_24, value_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l1385_7ba36f6e3a_21
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("path")
                                _stmt_stack[-1].append(value_30)
                                with _roots.heap.scope_context:
                                    try:
                                        value_31 = _Vector([], 0)
                                        local_t2p_l1386_3afbee3b07_31 = _roots.bind(_Cell(value_31))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_33 = _roots.keep(local_t2p_l1386_3afbee3b07_31)
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l1378_074fdf6454_1.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell("path")
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_34, value_39)
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l1386_3afbee3b07_31.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l1379_4a04cc4616_2.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_45)
                                        if value_46:
                                            value_48 = "oneOf"
                                            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                            _stmt_stack[-1].append(value_49)
                                            value_47 = value_49
                                        else:
                                            value_50 = "anyOf"
                                            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                            _stmt_stack[-1].append(value_51)
                                            value_47 = value_51
                                        value_52 = value_41.capacity
                                        try:
                                            value_41.cells.append(_Cell(value_47))
                                            value_53 = len(value_41.cells)
                                            value_41.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                            if value_41.capacity != value_52:
                                                value_41.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_54 = local_t2p_l1386_3afbee3b07_31.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l1384_fdd4fd397e_7.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = value_54.capacity
                                        try:
                                            value_54.cells.append(_Cell(value_55))
                                            value_57 = len(value_54.cells)
                                            value_54.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                            if value_54.capacity != value_56:
                                                value_54.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    value_58 = _roots.keep(local_t2p_l1386_3afbee3b07_31)
                                    value_59 = value_58
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_29, value_30, value_62)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = local_t2p_l1385_7ba36f6e3a_21
                            value_65 = value_64
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _roots.keep(_Vector([value_18, value_20, value_66], 3))
                        local_t2p_l1387_105cce1737_67 = _roots.bind(_Cell(value_67))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = _roots.keep(local_t2p_l1387_105cce1737_67)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("processSchema")
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(True)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_71, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                _roots.operands[0].append(value_74)
                return value_74
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f13822ece = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f13822ece(state, local_t2p_l1633_6d1d37446e_0, local_t2p_l1634_7cf79ce4ca_1, local_t2p_l1635_2082b84d04_2, local_t2p_l1636_4c9d6a5726_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f13822ece"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f13822ece, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_d7b99a5941fd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f13822ece:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f13822ece = True
    with state._heap.frame(state, (local_t2p_l1633_6d1d37446e_0, local_t2p_l1634_7cf79ce4ca_1, local_t2p_l1635_2082b84d04_2, local_t2p_l1636_4c9d6a5726_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:24552")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("rewriteKeyNames")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("function rewriteKeyNames(ctx) {\n    // an extracted key is resolved by the object `extractToDef` left in its place, so the map is built once rather than searched per reference. `_zod.toJSONSchema` can hand the same object to two schemas, so the first entry carrying a body wins, as a search would have found it.\n    const bySchema = new Map();\n    for (const entry of ctx.seen.values()) {\n        if (entry.def && !bySchema.has(entry.schema))\n            bySchema.set(entry.schema, entry);\n    }\n    const rewrites = new Map();\n    for (const record of pendingRecords.get(ctx) ?? []) {\n        const seen = ctx.seen.get(record);\n        const names = (seen?.def ?? seen?.schema)?.propertyNames;\n        if (!names || names === true || rewrites.has(names))\n            continue;\n        const rewritten = stringifyKeyNames(bySchema, names, new Set());\n        if (rewritten !== names)\n            rewrites.set(names, rewritten);\n    }\n    if (!rewrites.size)\n        return;\n    // the flatten has already copied each record's own properties onto every wrapper by reference, and an extracted body is another such copy, so every carrier holding a rewritten key is updated together\n    for (const entry of ctx.seen.values()) {\n        for (const carrier of [entry.schema, entry.def]) {\n            const rewritten = carrier && rewrites.get(carrier.propertyNames);\n            if (rewritten)\n                carrier.propertyNames = rewritten;\n        }\n    }\n}")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8aab908260(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8aab908260, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8aab908260), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l1633_6d1d37446e_0.get()
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l1637_e0c92e45a2_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l1637_e0c92e45a2_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("rewriteKeyNames")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_24, value_25, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_38ff4bbae1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_38ff4bbae1(state, local_t2p_l1981_c0379a5fc1_0, local_t2p_l1982_6cf48d280e_1, local_t2p_l1983_bde9d906fe_2, local_t2p_l1984_2b51bcf4b0_3, local_t2p_l1985_5cf8a280ac_4, local_t2p_l1986_f10bbc911d_5, local_t2p_l1987_b6d538e9cc_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38ff4bbae1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38ff4bbae1, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38ff4bbae1:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38ff4bbae1 = True
    with state._heap.frame(state, (local_t2p_l1981_c0379a5fc1_0, local_t2p_l1982_6cf48d280e_1, local_t2p_l1983_bde9d906fe_2, local_t2p_l1984_2b51bcf4b0_3, local_t2p_l1985_5cf8a280ac_4, local_t2p_l1986_f10bbc911d_5, local_t2p_l1987_b6d538e9cc_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("innerType")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1988_484bf9175f_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1988_484bf9175f_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("seen")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1989_b097d7e915_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1989_b097d7e915_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1988_484bf9175f_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1984_2b51bcf4b0_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_zod")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("innerType")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("processSchema")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("processSchema")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_28, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l1988_484bf9175f_10
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l1985_5cf8a280ac_4.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1987_b6d538e9cc_6.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _roots.keep(_Vector([value_38, value_40, value_42], 3))
                        local_t2p_l1990_3d7817d003_43 = _roots.bind(_Cell(value_43))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l1990_3d7817d003_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("processSchema")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_32, value_34, value_47, value_48, value_49)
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
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1989_b097d7e915_14
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l1985_5cf8a280ac_4.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("seen")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l1991_c8a5228dd7_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l1991_c8a5228dd7_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l1991_c8a5228dd7_56
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = "get"
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_59, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l1992_067d0656f1_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l1992_067d0656f1_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l1991_c8a5228dd7_56
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l1992_067d0656f1_63
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_66, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l1993_5c4acc44af_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l1993_5c4acc44af_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = local_t2p_l1993_5c4acc44af_69
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l1991_c8a5228dd7_56
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = local_t2p_l1992_067d0656f1_63
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    with _roots.heap.scope_context:
                        try:
                            value_77 = local_t2p_l1984_2b51bcf4b0_3.get()
                            value_78 = _Cell(value_77)
                            value_79 = _Vector([value_78], 1)
                            local_t2p_l1994_71b75ba5a0_79 = _roots.bind(_Cell(value_79))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_81 = _roots.keep(local_t2p_l1994_71b75ba5a0_79)
                        value_82 = value_81
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_72, value_74, value_76, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_88 = local_t2p_l1989_b097d7e915_14
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l1995_68253e7ea1_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l1995_68253e7ea1_90)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_92 = "ref"
                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                        local_t2p_l1996_356c446084_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l1996_356c446084_93)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_95 = local_t2p_l1988_484bf9175f_10
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                            _stmt_stack[-1].append(value_97)
                            local_t2p_l1997_acde40acd6_97 = value_97
                            _roots.scopes[-1].append(local_t2p_l1997_acde40acd6_97)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_99 = local_t2p_l1995_68253e7ea1_90
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l1996_356c446084_93
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l1997_acde40acd6_97
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(True)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_100, value_102, value_104, value_105)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_107 = local_t2p_l1997_acde40acd6_97
                        value_108 = value_107
                    value_109 = _roots.keep(value_108)
            except (_Return, _Thrown) as _stmt_error:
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
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46c79cb190 = False
def fn____npm_cache_packages_e149b34141797f1bdf_46c79cb190(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46c79cb190"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46c79cb190, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46c79cb190:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46c79cb190 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_09d2d9ea50.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c6b375264 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c6b375264(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c6b375264"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c6b375264, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c6b375264:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c6b375264 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_626cd07ee4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_becc23cbf7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_becc23cbf7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_becc23cbf7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_becc23cbf7, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_becc23cbf7:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_becc23cbf7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d7ae5b4f8e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b1f22a25c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b1f22a25c2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b1f22a25c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1f22a25c2, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1f22a25c2:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1f22a25c2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_59b76cc1d1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_593d52c322 = False
def fn____npm_cache_packages_e149b34141797f1bdf_593d52c322(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_593d52c322"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_593d52c322, unit_0ff292b212bb, unit_3608efc98909, unit_5f1acd6a945c, unit_78b5434cbb1f, unit_e3a01217c215, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_593d52c322:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_e as unit_3608efc98909
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_593d52c322 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_8ffc4220e1(state)
                    def clone():
                        return value_3()
                    return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_8ffc4220e1, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_8ffc4220e1), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_4a3270a8a1(state)
                    def clone():
                        return value_6()
                    return _Function(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_4a3270a8a1, invoke, clone, state._function_code(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_4a3270a8a1), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_c7617a175f.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_1ab525bff2(state)
                    def clone():
                        return value_12()
                    return _Function(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_1ab525bff2, invoke, clone, state._function_code(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_1ab525bff2), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_fa9ab2e5c2(state)
                    def clone():
                        return value_15()
                    return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_fa9ab2e5c2, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_fa9ab2e5c2), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa57c51c58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa57c51c58(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa57c51c58"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa57c51c58, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa57c51c58:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa57c51c58 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("addDivisor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2c33596cfe = False
def fn____npm_cache_packages_e149b34141797f1bdf_2c33596cfe(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c33596cfe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c33596cfe, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c33596cfe:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c33596cfe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("addPattern")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d93dc7216d = False
def fn____npm_cache_packages_e149b34141797f1bdf_d93dc7216d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d93dc7216d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d93dc7216d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d93dc7216d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d93dc7216d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("exactPatterns")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_91a04d2faf = False
def fn____npm_cache_packages_e149b34141797f1bdf_91a04d2faf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91a04d2faf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91a04d2faf, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91a04d2faf:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91a04d2faf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("dateProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8fca62a5b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8fca62a5b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8fca62a5b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8fca62a5b9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8fca62a5b9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8fca62a5b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("nonoptionalProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7ccaf361b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7ccaf361b8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7ccaf361b8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ccaf361b8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ccaf361b8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ccaf361b8 = True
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
