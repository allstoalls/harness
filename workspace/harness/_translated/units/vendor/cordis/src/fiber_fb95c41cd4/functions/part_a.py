# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_c0ee1b7a84 = False
def fn_vendor_cordis_src_fiber_ts_emitPluginDis_c0ee1b7a84(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_emitPluginDis_c0ee1b7a84"
    global _linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_c0ee1b7a84, unit_46d50e75275d, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_c0ee1b7a84:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_c0ee1b7a84 = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("args")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l36_817f2a98e4_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("callbacks")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l37_91a9f6584d_12 = value_12
                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l36_817f2a98e4_8.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = "internal/plugin"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        value_18 = _Cell(value_17)
                        value_19 = local_t2p_l35_b2aa569bbd_4.get()
                        value_20 = _Cell(value_19)
                        value_21 = _Vector([value_18, value_20], 2)
                        local_t2p_l38_1ba6fabe56_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l38_1ba6fabe56_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l37_91a9f6584d_12
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_32)
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_36():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_37 = local_t2p_l34_ff37ecc8ca_3.get()
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = _Cell(value_37)
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = _Cell("events")
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_38, value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    local_t2p_l39_f5e4bdac94_40 = value_40
                                                    _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_40)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_42 = local_t2p_l39_f5e4bdac94_40
                                                    value_43 = _Cell(value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = "dispatch"
                                                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = _Cell(value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_43, value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    local_t2p_l40_8779ef86a9_47 = value_47
                                                    _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_47)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_49 = local_t2p_l39_f5e4bdac94_40
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = local_t2p_l40_8779ef86a9_47
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_50, value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    local_t2p_l41_2e65edf862_53 = value_53
                                                    _roots.scopes[-1].append(local_t2p_l41_2e65edf862_53)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_55 = local_t2p_l41_2e65edf862_53
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = local_t2p_l39_f5e4bdac94_40
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = local_t2p_l40_8779ef86a9_47
                                                value_60 = _Cell(value_59)
                                                _stmt_stack[-1].append(value_60)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_61 = "emit"
                                                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = local_t2p_l36_817f2a98e4_8.get()
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _roots.keep(_Vector([value_63, value_67], 2))
                                                        local_t2p_l42_cf6373f4d7_68 = _roots.bind(_Cell(value_68))
                                                    value_70 = _roots.keep(local_t2p_l42_cf6373f4d7_68)
                                                    value_71 = value_70
                                                value_72 = _Cell(value_71)
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_56, value_58, value_60, value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = value_73
                                            return value_74
                                        value_75 = _roots.keep(value_36())
                                        local_t2p_l43_afdf41e8b9_75 = value_75
                                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_75)
                                    _stmt_stack.append([])
                                    try:
                                        value_77 = local_t2p_l37_91a9f6584d_12
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = local_t2p_l43_afdf41e8b9_75
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_78, value_80)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_82 = local_t2p_l43_afdf41e8b9_75
                                    value_83 = value_82
                                value_84 = _roots.keep(value_83)
                    except _Thrown as value_35:
                        if value_35.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l44_98e87f3811_84 = _roots.bind(_Cell(value_35.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_86 = local_t2p_l34_ff37ecc8ca_3.get()
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell("logger")
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_87, value_88)
                                            _stmt_stack[-1].append(value_89)
                                            local_t2p_l45_43479e4ff3_89 = value_89
                                            _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_89)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_91 = local_t2p_l45_43479e4ff3_89
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = "error"
                                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_92, value_95)
                                            _stmt_stack[-1].append(value_96)
                                            local_t2p_l46_1d7e83e9bb_96 = value_96
                                            _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_96)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_98 = local_t2p_l45_43479e4ff3_89
                                            value_99 = _Cell(value_98)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = local_t2p_l46_1d7e83e9bb_96
                                            value_101 = _Cell(value_100)
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_99, value_101)
                                            _stmt_stack[-1].append(value_102)
                                            local_t2p_l47_e24738c294_102 = value_102
                                            _roots.scopes[-1].append(local_t2p_l47_e24738c294_102)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_104 = local_t2p_l47_e24738c294_102
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = local_t2p_l45_43479e4ff3_89
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = local_t2p_l46_1d7e83e9bb_96
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        def value_110():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_111 = local_t2p_l44_98e87f3811_84.get()
                                                    value_112 = _Cell(value_111)
                                                    value_113 = _Vector([value_112], 1)
                                                    local_t2p_l48_6e13c3f6c3_113 = _roots.bind(_Cell(value_113))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_115 = _roots.keep(local_t2p_l48_6e13c3f6c3_113)
                                                value_116 = value_115
                                            return value_116
                                        value_117 = _roots.keep(value_110())
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_105, value_107, value_109, value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = value_119
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_121)
                                    raise _Return(value_121)
                                except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l37_91a9f6584d_12
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsForOfStart_281304____ff684afb2c(state, value_125)
                        _stmt_stack[-1].append(value_126)
                        local_t2p_l49_dfa465f779_126 = _roots.bind(_Cell(value_126))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_128 = local_t2p_l49_dfa465f779_126.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(0.0)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfNext_284618____f72e68ef71(state, value_129, value_130)
                        local_t2p_l50_a93244f920_131 = value_131
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_133 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_135 = local_t2p_l50_a93244f920_131
                                            value_136 = value_135 >= 0.0
                                            value_137 = value_136
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_137:
                                            break
                                        try:
                                            def value_138():
                                                nonlocal local_t2p_l50_a93244f920_131
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_139 = local_t2p_l49_dfa465f779_126.get()
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = local_t2p_l50_a93244f920_131
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsForOfAt_286145____ed41813dc3(state, value_140, value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        local_t2p_l51_495981ac44_143 = value_143
                                                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_143)
                                                    with _roots.heap.statement_context:
                                                        value_145 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_147 = _Cell("returned")
                                                                        _stmt_stack[-1].append(value_147)
                                                                        value_148 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_148)
                                                                        value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_147, value_148)
                                                                        _stmt_stack[-1].append(value_149)
                                                                        local_t2p_l52_4223434bf1_149 = _roots.bind(_Cell(value_149))
                                                                    with _roots.heap.statement_context:
                                                                        value_151 = local_t2p_l52_4223434bf1_149.get()
                                                                        _stmt_stack[-1].append(value_151)
                                                                        value_152 = _Cell(value_151)
                                                                        _stmt_stack[-1].append(value_152)
                                                                        value_153 = local_t2p_l51_495981ac44_143
                                                                        value_154 = _Cell(value_153)
                                                                        _stmt_stack[-1].append(value_154)
                                                                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_155)
                                                                        value_156 = _Cell(value_155)
                                                                        _stmt_stack[-1].append(value_156)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_157 = _Vector([], 0)
                                                                                local_t2p_l53_5fc9cb59f5_157 = _roots.bind(_Cell(value_157))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_159 = _roots.keep(local_t2p_l53_5fc9cb59f5_157)
                                                                                value_160 = _Cell(value_159)
                                                                                _stmt_stack[-1].append(value_160)
                                                                                value_161 = local_t2p_l36_817f2a98e4_8.get()
                                                                                _stmt_stack[-1].append(value_161)
                                                                                value_162 = _Cell(value_161)
                                                                                _stmt_stack[-1].append(value_162)
                                                                                value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                                                                                _stmt_stack[-1].append(value_163)
                                                                                value_164 = _Cell(value_163)
                                                                                _stmt_stack[-1].append(value_164)
                                                                                value_165 = unit_73e301235121.fn_t2p_rt_core_ts_jsSpreadInto_287229____f4274b8655(state, value_160, value_164)
                                                                            value_166 = _roots.keep(local_t2p_l53_5fc9cb59f5_157)
                                                                            value_167 = value_166
                                                                        value_168 = _Cell(value_167)
                                                                        _stmt_stack[-1].append(value_168)
                                                                        value_169 = _Cell("callback")
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_170 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_170)
                                                                        value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_154, value_156, value_168, value_169, value_170)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        value_172 = _Cell(value_171)
                                                                        _stmt_stack[-1].append(value_172)
                                                                        value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_152, value_172)
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_174():
                                                                                            nonlocal local_t2p_l50_a93244f920_131
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_175 = _Cell("Promise")
                                                                                                    _stmt_stack[-1].append(value_175)
                                                                                                    value_176 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_176)
                                                                                                    value_177 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_175, value_176)
                                                                                                    _stmt_stack[-1].append(value_177)
                                                                                                    local_t2p_l54_0591951947_177 = value_177
                                                                                                    _roots.scopes[-1].append(local_t2p_l54_0591951947_177)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_179 = local_t2p_l54_0591951947_177
                                                                                                    value_180 = _Cell(value_179)
                                                                                                    _stmt_stack[-1].append(value_180)
                                                                                                    value_181 = "resolve"
                                                                                                    value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                                                                                                    _stmt_stack[-1].append(value_182)
                                                                                                    value_183 = _Cell(value_182)
                                                                                                    _stmt_stack[-1].append(value_183)
                                                                                                    value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_180, value_183)
                                                                                                    _stmt_stack[-1].append(value_184)
                                                                                                    local_t2p_l55_88de113ff7_184 = value_184
                                                                                                    _roots.scopes[-1].append(local_t2p_l55_88de113ff7_184)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_186 = local_t2p_l54_0591951947_177
                                                                                                    value_187 = _Cell(value_186)
                                                                                                    _stmt_stack[-1].append(value_187)
                                                                                                    value_188 = local_t2p_l55_88de113ff7_184
                                                                                                    value_189 = _Cell(value_188)
                                                                                                    _stmt_stack[-1].append(value_189)
                                                                                                    value_190 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_187, value_189)
                                                                                                    _stmt_stack[-1].append(value_190)
                                                                                                    local_t2p_l56_3eec12e389_190 = value_190
                                                                                                    _roots.scopes[-1].append(local_t2p_l56_3eec12e389_190)
                                                                                                value_192 = local_t2p_l56_3eec12e389_190
                                                                                                value_193 = _Cell(value_192)
                                                                                                _stmt_stack[-1].append(value_193)
                                                                                                value_194 = local_t2p_l54_0591951947_177
                                                                                                value_195 = _Cell(value_194)
                                                                                                _stmt_stack[-1].append(value_195)
                                                                                                value_196 = local_t2p_l55_88de113ff7_184
                                                                                                value_197 = _Cell(value_196)
                                                                                                _stmt_stack[-1].append(value_197)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_198 = local_t2p_l52_4223434bf1_149.get()
                                                                                                        _stmt_stack[-1].append(value_198)
                                                                                                        value_199 = _Cell(value_198)
                                                                                                        _stmt_stack[-1].append(value_199)
                                                                                                        value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199)
                                                                                                        _stmt_stack[-1].append(value_200)
                                                                                                        value_201 = _Cell(value_200)
                                                                                                        _stmt_stack[-1].append(value_201)
                                                                                                        value_202 = _roots.keep(_Vector([value_201], 1))
                                                                                                        local_t2p_l57_b6d032597d_202 = _roots.bind(_Cell(value_202))
                                                                                                    value_204 = _roots.keep(local_t2p_l57_b6d032597d_202)
                                                                                                    value_205 = value_204
                                                                                                value_206 = _Cell(value_205)
                                                                                                _stmt_stack[-1].append(value_206)
                                                                                                value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_193, value_195, value_197, value_206)
                                                                                                _stmt_stack[-1].append(value_207)
                                                                                                value_208 = value_207
                                                                                            return value_208
                                                                                        value_209 = _roots.keep(value_174())
                                                                                        local_t2p_l58_6c79e4146d_209 = value_209
                                                                                        _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_209)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_211 = local_t2p_l58_6c79e4146d_209
                                                                                        value_212 = _Cell(value_211)
                                                                                        _stmt_stack[-1].append(value_212)
                                                                                        value_213 = "catch"
                                                                                        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
                                                                                        _stmt_stack[-1].append(value_214)
                                                                                        value_215 = _Cell(value_214)
                                                                                        _stmt_stack[-1].append(value_215)
                                                                                        value_216 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_212, value_215)
                                                                                        _stmt_stack[-1].append(value_216)
                                                                                        local_t2p_l59_1390630493_216 = value_216
                                                                                        _roots.scopes[-1].append(local_t2p_l59_1390630493_216)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_218 = local_t2p_l58_6c79e4146d_209
                                                                                        value_219 = _Cell(value_218)
                                                                                        _stmt_stack[-1].append(value_219)
                                                                                        value_220 = local_t2p_l59_1390630493_216
                                                                                        value_221 = _Cell(value_220)
                                                                                        _stmt_stack[-1].append(value_221)
                                                                                        value_222 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_219, value_221)
                                                                                        _stmt_stack[-1].append(value_222)
                                                                                        local_t2p_l60_9f8a8b22eb_222 = value_222
                                                                                        _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_222)
                                                                                    value_224 = local_t2p_l60_9f8a8b22eb_222
                                                                                    value_225 = _Cell(value_224)
                                                                                    _stmt_stack[-1].append(value_225)
                                                                                    value_226 = local_t2p_l58_6c79e4146d_209
                                                                                    value_227 = _Cell(value_226)
                                                                                    _stmt_stack[-1].append(value_227)
                                                                                    value_228 = local_t2p_l59_1390630493_216
                                                                                    value_229 = _Cell(value_228)
                                                                                    _stmt_stack[-1].append(value_229)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_230 = _Cell("")
                                                                                            _stmt_stack[-1].append(value_230)
                                                                                            value_231 = _Cell(1.0)
                                                                                            _stmt_stack[-1].append(value_231)
                                                                                            value_232 = _Cell("")
                                                                                            _stmt_stack[-1].append(value_232)
                                                                                            value_233 = _Cell(False)
                                                                                            _stmt_stack[-1].append(value_233)
                                                                                            value_234 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_234)
                                                                                            value_235 = local_t2p_l34_ff37ecc8ca_3.get()
                                                                                            _stmt_stack[-1].append(value_235)
                                                                                            value_236 = _Cell(value_235)
                                                                                            _stmt_stack[-1].append(value_236)
                                                                                            def value_237(capture0):
                                                                                                def invoke(argument1, argument2, argument3, argument4):
                                                                                                    return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_5327_72dd3601d3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                                def clone():
                                                                                                    value_238 = capture0.get()
                                                                                                    value_239 = _storage._copy_e18b50ad06c684(value_238, True)
                                                                                                    value_240 = _Cell(value_239)
                                                                                                    return value_237(value_240)
                                                                                                return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_5327_72dd3601d3, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_5327_72dd3601d3), (state, capture0,))
                                                                                            value_241 = _roots.keep(value_237(value_236))
                                                                                            value_242 = _Cell(value_241)
                                                                                            _stmt_stack[-1].append(value_242)
                                                                                            value_243 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_230, value_231, value_232, value_233, value_234, value_242)
                                                                                            _stmt_stack[-1].append(value_243)
                                                                                            value_244 = _Cell(value_243)
                                                                                            _stmt_stack[-1].append(value_244)
                                                                                            value_245 = _roots.keep(_Vector([value_244], 1))
                                                                                            local_t2p_l61_2f58a2b6a6_245 = _roots.bind(_Cell(value_245))
                                                                                        value_247 = _roots.keep(local_t2p_l61_2f58a2b6a6_245)
                                                                                        value_248 = value_247
                                                                                    value_249 = _Cell(value_248)
                                                                                    _stmt_stack[-1].append(value_249)
                                                                                    value_250 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_225, value_227, value_229, value_249)
                                                                                    _stmt_stack[-1].append(value_250)
                                                                                    value_251 = value_250
                                                                            value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_252)
                                                                            value_253 = value_252
                                                            except _Thrown as value_146:
                                                                if value_146.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l62_b3013a9588_253 = _roots.bind(_Cell(value_146.value))
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_255 = local_t2p_l34_ff37ecc8ca_3.get()
                                                                                    _stmt_stack[-1].append(value_255)
                                                                                    value_256 = _Cell(value_255)
                                                                                    _stmt_stack[-1].append(value_256)
                                                                                    value_257 = _Cell("logger")
                                                                                    _stmt_stack[-1].append(value_257)
                                                                                    value_258 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_256, value_257)
                                                                                    _stmt_stack[-1].append(value_258)
                                                                                    local_t2p_l63_db453540ac_258 = value_258
                                                                                    _roots.scopes[-1].append(local_t2p_l63_db453540ac_258)
                                                                                with _roots.heap.statement_context:
                                                                                    value_260 = local_t2p_l63_db453540ac_258
                                                                                    value_261 = _Cell(value_260)
                                                                                    _stmt_stack[-1].append(value_261)
                                                                                    value_262 = "error"
                                                                                    value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                                                                                    _stmt_stack[-1].append(value_263)
                                                                                    value_264 = _Cell(value_263)
                                                                                    _stmt_stack[-1].append(value_264)
                                                                                    value_265 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_261, value_264)
                                                                                    _stmt_stack[-1].append(value_265)
                                                                                    local_t2p_l64_adcd6ff785_265 = value_265
                                                                                    _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_265)
                                                                                with _roots.heap.statement_context:
                                                                                    value_267 = local_t2p_l63_db453540ac_258
                                                                                    value_268 = _Cell(value_267)
                                                                                    _stmt_stack[-1].append(value_268)
                                                                                    value_269 = local_t2p_l64_adcd6ff785_265
                                                                                    value_270 = _Cell(value_269)
                                                                                    _stmt_stack[-1].append(value_270)
                                                                                    value_271 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_268, value_270)
                                                                                    _stmt_stack[-1].append(value_271)
                                                                                    local_t2p_l65_f9c133897b_271 = value_271
                                                                                    _roots.scopes[-1].append(local_t2p_l65_f9c133897b_271)
                                                                                value_273 = local_t2p_l65_f9c133897b_271
                                                                                value_274 = _Cell(value_273)
                                                                                _stmt_stack[-1].append(value_274)
                                                                                value_275 = local_t2p_l63_db453540ac_258
                                                                                value_276 = _Cell(value_275)
                                                                                _stmt_stack[-1].append(value_276)
                                                                                value_277 = local_t2p_l64_adcd6ff785_265
                                                                                value_278 = _Cell(value_277)
                                                                                _stmt_stack[-1].append(value_278)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_279 = local_t2p_l62_b3013a9588_253.get()
                                                                                        value_280 = _Cell(value_279)
                                                                                        value_281 = _Vector([value_280], 1)
                                                                                        local_t2p_l66_5e235f308e_281 = _roots.bind(_Cell(value_281))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_283 = _roots.keep(local_t2p_l66_5e235f308e_281)
                                                                                    value_284 = value_283
                                                                                value_285 = _Cell(value_284)
                                                                                _stmt_stack[-1].append(value_285)
                                                                                value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_274, value_276, value_278, value_285)
                                                                                _stmt_stack[-1].append(value_286)
                                                                                value_287 = value_286
                                                                else:
                                                                    raise
                                                        except BaseException as value_146:
                                                            value_145 = value_146
                                                        if not isinstance(value_145, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_145):
                                                                    pass
                                                            except BaseException as value_146:
                                                                value_145 = value_146
                                                        if value_145 is not None:
                                                            raise value_145
                                            value_138()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_288():
                                                nonlocal local_t2p_l50_a93244f920_131
                                                _stmt_stack.append([])
                                                try:
                                                    value_289 = local_t2p_l49_dfa465f779_126.get()
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = _Cell(value_289)
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = local_t2p_l50_a93244f920_131
                                                    value_292 = value_291 + 1.0
                                                    value_293 = _Cell(value_292)
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfNext_284618____f72e68ef71(state, value_290, value_293)
                                                    local_t2p_l50_a93244f920_131 = value_294
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_288()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_134:
                                if value_134.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l67_c324e1f797_294 = _roots.bind(_Cell(value_134.value))
                                        with _roots.heap.statement_context:
                                            value_296 = None
                                            try:
                                                try:
                                                    def value_298():
                                                        nonlocal local_t2p_l50_a93244f920_131
                                                        with _roots.heap.statement_context:
                                                            value_299 = local_t2p_l49_dfa465f779_126.get()
                                                            _stmt_stack[-1].append(value_299)
                                                            value_300 = _Cell(value_299)
                                                            _stmt_stack[-1].append(value_300)
                                                            value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_283766____06fd5fbe8f(state, value_300)
                                                    value_298()
                                                except _Thrown as value_297:
                                                    if value_297.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l68_7c1e8a52bd_301 = _roots.bind(_Cell(value_297.value))
                                                    else:
                                                        raise
                                            except BaseException as value_297:
                                                value_296 = value_297
                                            if not isinstance(value_296, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_296):
                                                        pass
                                                except BaseException as value_297:
                                                    value_296 = value_297
                                            if value_296 is not None:
                                                raise value_296
                                        _stmt_stack.append([])
                                        try:
                                            value_303 = local_t2p_l67_c324e1f797_294.get()
                                            _stmt_stack[-1].append(value_303)
                                            raise _Thrown("_exception_e18b50ad06c684", value_303, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_134:
                            value_133 = value_134
                        if not isinstance(value_133, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_133):
                                    _stmt_stack.append([])
                                    try:
                                        value_304 = local_t2p_l49_dfa465f779_126.get()
                                        _stmt_stack[-1].append(value_304)
                                        value_305 = _Cell(value_304)
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_283766____06fd5fbe8f(state, value_305)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_134:
                                value_133 = value_134
                        if value_133 is not None:
                            raise value_133
            _stmt_stack.append([])
            try:
                value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_307)
                raise _Return(value_307)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, local_t2p_l125_dfc203f750_2, local_t2p_l126_a538c967b7_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654, unit_4d89f1d7a209, unit_7d0fb497d195
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1881_6b4dcb7654 = True
    with state._heap.frame(state, (local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, local_t2p_l125_dfc203f750_2, local_t2p_l126_a538c967b7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l123_b768544202_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l125_dfc203f750_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l124_90f030d837_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l126_a538c967b7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_method_18_ad1e606f40(state, value_6, value_8, value_10, value_15)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_7957d33f4d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_142_7957d33f4d(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5, local_t2p_l247_8ba40fafca_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_142_7957d33f4d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_7957d33f4d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_7957d33f4d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_142_7957d33f4d = True
    with state._heap.frame(state, (local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, local_t2p_l244_a1c0e986e2_3, local_t2p_l245_2dbae27358_4, local_t2p_l246_0cb76d6b74_5, local_t2p_l247_8ba40fafca_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l247_8ba40fafca_6.get()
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1323_1712f152c8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1323_1712f152c8(state, local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2, local_t2p_l441_8510a59661_3, local_t2p_l442_981916214f_4, local_t2p_l443_7cdff1acde_5, local_t2p_l444_0c7325cf67_6, local_t2p_l445_8af2c7bced_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1323_1712f152c8"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1323_1712f152c8, unit_2f3b6f3333d2, unit_4d89f1d7a209
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1323_1712f152c8:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1323_1712f152c8 = True
    with state._heap.frame(state, (local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2, local_t2p_l441_8510a59661_3, local_t2p_l442_981916214f_4, local_t2p_l443_7cdff1acde_5, local_t2p_l444_0c7325cf67_6, local_t2p_l445_8af2c7bced_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l438_aa2616c465_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l439_3c123da189_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l440_8d797c0d3a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l441_8510a59661_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l445_8af2c7bced_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l442_981916214f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l443_7cdff1acde_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l445_8af2c7bced_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_fn_13231__55a81c8d1a(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_15903__91fdc64c0d = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_15903__91fdc64c0d(state, local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3, local_t2p_l474_1c07885d0b_4, local_t2p_l475_7e914a0058_5, local_t2p_l476_ffeb3cef7b_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_15903__91fdc64c0d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_15903__91fdc64c0d, unit_3d0c4d3b503e, unit_514c3ba0a3be, unit_5af20307eeeb, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_15903__91fdc64c0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_15903__91fdc64c0d = True
    with state._heap.frame(state, (local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3, local_t2p_l474_1c07885d0b_4, local_t2p_l475_7e914a0058_5, local_t2p_l476_ffeb3cef7b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("task")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l477_c38470c0d3_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l472_0e053d156a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l473_c953517ffb_3.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        raise _Return(value_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        try:
                            value_20 = True
                            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                            local_t2p_l478_ae37251f97_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l478_ae37251f97_21)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l472_0e053d156a_2.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l478_ae37251f97_21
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
                        value_28 = local_t2p_l478_ae37251f97_21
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
                value_31 = local_t2p_l477_c38470c0d3_10.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_36 = local_t2p_l471_c83676c4ec_1.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        local_t2p_l479_05409d6a8c_38 = value_38
                                        _roots.scopes[-1].append(local_t2p_l479_05409d6a8c_38)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_40 = local_t2p_l479_05409d6a8c_38
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = "splice"
                                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_41, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        local_t2p_l480_3616a0eccc_45 = value_45
                                        _roots.scopes[-1].append(local_t2p_l480_3616a0eccc_45)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_47 = local_t2p_l479_05409d6a8c_38
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l480_3616a0eccc_45
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_48, value_50)
                                        _stmt_stack[-1].append(value_51)
                                        local_t2p_l481_b96326ab50_51 = value_51
                                        _roots.scopes[-1].append(local_t2p_l481_b96326ab50_51)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_53 = local_t2p_l481_b96326ab50_51
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l479_05409d6a8c_38
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l480_3616a0eccc_45
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_59 = 0.0
                                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                                            value_61 = _Cell(value_60)
                                            value_62 = _Vector([value_61], 1)
                                            local_t2p_l482_951451dd01_62 = _roots.bind(_Cell(value_62))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_64 = _roots.keep(local_t2p_l482_951451dd01_62)
                                        value_65 = value_64
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_54, value_56, value_58, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = value_67
                                local_t2p_l483_22f2ebc3d5_68 = value_68
                                _roots.scopes[-1].append(local_t2p_l483_22f2ebc3d5_68)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l483_22f2ebc3d5_68
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = "reverse"
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_71, value_74)
                                _stmt_stack[-1].append(value_75)
                                local_t2p_l484_6f79ce13b2_75 = value_75
                                _roots.scopes[-1].append(local_t2p_l484_6f79ce13b2_75)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l483_22f2ebc3d5_68
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l484_6f79ce13b2_75
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_78, value_80)
                                _stmt_stack[-1].append(value_81)
                                local_t2p_l485_5c45851d91_81 = value_81
                                _roots.scopes[-1].append(local_t2p_l485_5c45851d91_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = local_t2p_l485_5c45851d91_81
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l483_22f2ebc3d5_68
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l484_6f79ce13b2_75
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = _Vector([], 0)
                                    local_t2p_l486_cac44bebe9_89 = _roots.bind(_Cell(value_89))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_91 = _roots.keep(local_t2p_l486_cac44bebe9_89)
                                value_92 = value_91
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_84, value_86, value_88, value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = value_94
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsForOfStart_281304____ff684afb2c(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        local_t2p_l487_b0a398fc1c_97 = _roots.bind(_Cell(value_97))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l487_b0a398fc1c_97.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(0.0)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfNext_284618____f72e68ef71(state, value_100, value_101)
                        local_t2p_l488_78b76163f2_102 = value_102
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_104 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_106 = local_t2p_l488_78b76163f2_102
                                            value_107 = value_106 >= 0.0
                                            value_108 = value_107
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_108:
                                            break
                                        try:
                                            def value_109():
                                                nonlocal local_t2p_l488_78b76163f2_102
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_110 = local_t2p_l487_b0a398fc1c_97.get()
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = local_t2p_l488_78b76163f2_102
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsForOfAt_286145____ed41813dc3(state, value_111, value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        local_t2p_l489_42336b02b8_114 = value_114
                                                        _roots.scopes[-1].append(local_t2p_l489_42336b02b8_114)
                                                    with _roots.heap.statement_context:
                                                        value_116 = local_t2p_l477_c38470c0d3_10.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_119)
                                                        if value_120:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_121 = local_t2p_l477_c38470c0d3_10.get()
                                                                                    _stmt_stack[-1].append(value_121)
                                                                                    value_122 = _Cell(value_121)
                                                                                    _stmt_stack[-1].append(value_122)
                                                                                    value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                                                                    _stmt_stack[-1].append(value_123)
                                                                                    local_t2p_l490_58e23165ad_123 = value_123
                                                                                    _roots.scopes[-1].append(local_t2p_l490_58e23165ad_123)
                                                                                with _roots.heap.statement_context:
                                                                                    value_125 = local_t2p_l490_58e23165ad_123
                                                                                    value_126 = _Cell(value_125)
                                                                                    _stmt_stack[-1].append(value_126)
                                                                                    value_127 = "then"
                                                                                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                                                                    _stmt_stack[-1].append(value_128)
                                                                                    value_129 = _Cell(value_128)
                                                                                    _stmt_stack[-1].append(value_129)
                                                                                    value_130 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_126, value_129)
                                                                                    _stmt_stack[-1].append(value_130)
                                                                                    local_t2p_l491_126243e8fb_130 = value_130
                                                                                    _roots.scopes[-1].append(local_t2p_l491_126243e8fb_130)
                                                                                with _roots.heap.statement_context:
                                                                                    value_132 = local_t2p_l490_58e23165ad_123
                                                                                    value_133 = _Cell(value_132)
                                                                                    _stmt_stack[-1].append(value_133)
                                                                                    value_134 = local_t2p_l491_126243e8fb_130
                                                                                    value_135 = _Cell(value_134)
                                                                                    _stmt_stack[-1].append(value_135)
                                                                                    value_136 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_133, value_135)
                                                                                    _stmt_stack[-1].append(value_136)
                                                                                    local_t2p_l492_e3178678e3_136 = value_136
                                                                                    _roots.scopes[-1].append(local_t2p_l492_e3178678e3_136)
                                                                                value_138 = local_t2p_l492_e3178678e3_136
                                                                                value_139 = _Cell(value_138)
                                                                                _stmt_stack[-1].append(value_139)
                                                                                value_140 = local_t2p_l490_58e23165ad_123
                                                                                value_141 = _Cell(value_140)
                                                                                _stmt_stack[-1].append(value_141)
                                                                                value_142 = local_t2p_l491_126243e8fb_130
                                                                                value_143 = _Cell(value_142)
                                                                                _stmt_stack[-1].append(value_143)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_144 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_144)
                                                                                        value_145 = _Cell(0.0)
                                                                                        _stmt_stack[-1].append(value_145)
                                                                                        value_146 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_146)
                                                                                        value_147 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_147)
                                                                                        value_148 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_148)
                                                                                        value_149 = local_t2p_l470_0dc2b312c2_0.get()
                                                                                        _stmt_stack[-1].append(value_149)
                                                                                        value_150 = _Cell(value_149)
                                                                                        _stmt_stack[-1].append(value_150)
                                                                                        value_151 = local_t2p_l489_42336b02b8_114
                                                                                        value_152 = _Cell(value_151)
                                                                                        _stmt_stack[-1].append(value_152)
                                                                                        def value_153(capture0, capture1):
                                                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1612_5f7e915816(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                            def clone():
                                                                                                value_154 = capture0.get()
                                                                                                value_155 = _Cell(value_154)
                                                                                                value_156 = capture1.get()
                                                                                                value_157 = _storage._copy_e18b50ad06c684(value_156, True)
                                                                                                value_158 = _Cell(value_157)
                                                                                                return value_153(value_155, value_158)
                                                                                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1612_5f7e915816, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_1612_5f7e915816), (state, capture0, capture1,))
                                                                                        value_159 = _roots.keep(value_153(value_150, value_152))
                                                                                        value_160 = _Cell(value_159)
                                                                                        _stmt_stack[-1].append(value_160)
                                                                                        value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_144, value_145, value_146, value_147, value_148, value_160)
                                                                                        _stmt_stack[-1].append(value_161)
                                                                                        value_162 = _Cell(value_161)
                                                                                        _stmt_stack[-1].append(value_162)
                                                                                        value_163 = _roots.keep(_Vector([value_162], 1))
                                                                                        local_t2p_l493_fa8f39ed4f_163 = _roots.bind(_Cell(value_163))
                                                                                    value_165 = _roots.keep(local_t2p_l493_fa8f39ed4f_163)
                                                                                    value_166 = value_165
                                                                                value_167 = _Cell(value_166)
                                                                                _stmt_stack[-1].append(value_167)
                                                                                value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_139, value_141, value_143, value_167)
                                                                                _stmt_stack[-1].append(value_168)
                                                                                value_169 = value_168
                                                                            local_t2p_l494_ab787e6efb_169 = value_169
                                                                            _roots.scopes[-1].append(local_t2p_l494_ab787e6efb_169)
                                                                        with _roots.heap.statement_context:
                                                                            value_171 = local_t2p_l477_c38470c0d3_10.get()
                                                                            _stmt_stack[-1].append(value_171)
                                                                            value_172 = _Cell(value_171)
                                                                            _stmt_stack[-1].append(value_172)
                                                                            value_173 = local_t2p_l494_ab787e6efb_169
                                                                            value_174 = _Cell(value_173)
                                                                            _stmt_stack[-1].append(value_174)
                                                                            value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_172, value_174)
                                                                        value_176 = local_t2p_l494_ab787e6efb_169
                                                                        value_177 = value_176
                                                                    value_178 = _roots.keep(value_177)
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_179 = _Cell("result")
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_180)
                                                                    value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_179, value_180)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    local_t2p_l495_67f356c5ec_181 = value_181
                                                                    _roots.scopes[-1].append(local_t2p_l495_67f356c5ec_181)
                                                                with _roots.heap.statement_context:
                                                                    value_183 = local_t2p_l495_67f356c5ec_181
                                                                    value_184 = _Cell(value_183)
                                                                    _stmt_stack[-1].append(value_184)
                                                                    value_185 = _Cell("vendor_cordis_src_fiber_ts:4722")
                                                                    _stmt_stack[-1].append(value_185)
                                                                    value_186 = _Cell("runDisposable")
                                                                    _stmt_stack[-1].append(value_186)
                                                                    value_187 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = _Cell("")
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_189)
                                                                    value_190 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    def value_191():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_81a5275501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_191()
                                                                        return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_81a5275501, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_vend_81a5275501), (state, ))
                                                                    value_192 = _roots.keep(value_191())
                                                                    value_193 = _Cell(value_192)
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_e64255e319(state, value_185, value_186, value_187, value_188, value_189, value_190, value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = _Cell(value_194)
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = _Cell(value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_198 = local_t2p_l489_42336b02b8_114
                                                                            value_199 = _Cell(value_198)
                                                                            value_200 = _Vector([value_199], 1)
                                                                            local_t2p_l496_5b2a6fdfe1_200 = _roots.bind(_Cell(value_200))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_202 = _roots.keep(local_t2p_l496_5b2a6fdfe1_200)
                                                                        value_203 = value_202
                                                                    value_204 = _Cell(value_203)
                                                                    _stmt_stack[-1].append(value_204)
                                                                    value_205 = _Cell("runDisposable")
                                                                    _stmt_stack[-1].append(value_205)
                                                                    value_206 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_206)
                                                                    value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_195, value_197, value_204, value_205, value_206)
                                                                    _stmt_stack[-1].append(value_207)
                                                                    value_208 = _Cell(value_207)
                                                                    _stmt_stack[-1].append(value_208)
                                                                    value_209 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_184, value_208)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_210 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                            _stmt_stack[-1].append(value_210)
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = _Cell("isObject")
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = _Cell("isObject")
                                                                            _stmt_stack[-1].append(value_213)
                                                                            value_214 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_211, value_212, value_213)
                                                                            _stmt_stack[-1].append(value_214)
                                                                            value_215 = _Cell(value_214)
                                                                            _stmt_stack[-1].append(value_215)
                                                                            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_216)
                                                                            value_217 = _Cell(value_216)
                                                                            _stmt_stack[-1].append(value_217)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_218 = local_t2p_l495_67f356c5ec_181
                                                                                    value_219 = _Cell(value_218)
                                                                                    _stmt_stack[-1].append(value_219)
                                                                                    value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                                                                                    _stmt_stack[-1].append(value_220)
                                                                                    value_221 = _Cell(value_220)
                                                                                    _stmt_stack[-1].append(value_221)
                                                                                    value_222 = _roots.keep(_Vector([value_221], 1))
                                                                                    local_t2p_l497_ae6655a79d_222 = _roots.bind(_Cell(value_222))
                                                                                value_224 = _roots.keep(local_t2p_l497_ae6655a79d_222)
                                                                                value_225 = value_224
                                                                            value_226 = _Cell(value_225)
                                                                            _stmt_stack[-1].append(value_226)
                                                                            value_227 = _Cell("isObject")
                                                                            _stmt_stack[-1].append(value_227)
                                                                            value_228 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_228)
                                                                            value_229 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_215, value_217, value_226, value_227, value_228)
                                                                            _stmt_stack[-1].append(value_229)
                                                                            local_t2p_l498_469f77a78e_229 = value_229
                                                                            _roots.scopes[-1].append(local_t2p_l498_469f77a78e_229)
                                                                        value_231 = local_t2p_l498_469f77a78e_229
                                                                        value_232 = _Cell(value_231)
                                                                        _stmt_stack[-1].append(value_232)
                                                                        value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_232)
                                                                        if value_233:
                                                                            value_235 = local_t2p_l495_67f356c5ec_181
                                                                            value_236 = _Cell(value_235)
                                                                            _stmt_stack[-1].append(value_236)
                                                                            value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                                                                            _stmt_stack[-1].append(value_237)
                                                                            value_238 = _Cell(value_237)
                                                                            _stmt_stack[-1].append(value_238)
                                                                            value_239 = "then"
                                                                            value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                                                                            _stmt_stack[-1].append(value_240)
                                                                            value_241 = _Cell(value_240)
                                                                            _stmt_stack[-1].append(value_241)
                                                                            value_242 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsIn_392927____734d104ebe(state, value_238, value_241)
                                                                            value_243 = value_242
                                                                            value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_243,))
                                                                            _stmt_stack[-1].append(value_244)
                                                                            value_234 = value_244
                                                                        else:
                                                                            value_245 = local_t2p_l498_469f77a78e_229
                                                                            value_234 = value_245
                                                                        value_246 = _roots.keep(value_234)
                                                                    value_247 = _Cell(value_246)
                                                                    _stmt_stack[-1].append(value_247)
                                                                    value_248 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_247)
                                                                    if value_248:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_249 = local_t2p_l495_67f356c5ec_181
                                                                                        value_250 = _Cell(value_249)
                                                                                        _stmt_stack[-1].append(value_250)
                                                                                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                                                                        _stmt_stack[-1].append(value_251)
                                                                                        local_t2p_l499_e1383f4d52_251 = value_251
                                                                                        _roots.scopes[-1].append(local_t2p_l499_e1383f4d52_251)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_253 = local_t2p_l477_c38470c0d3_10.get()
                                                                                        _stmt_stack[-1].append(value_253)
                                                                                        value_254 = _Cell(value_253)
                                                                                        _stmt_stack[-1].append(value_254)
                                                                                        value_255 = local_t2p_l499_e1383f4d52_251
                                                                                        value_256 = _Cell(value_255)
                                                                                        _stmt_stack[-1].append(value_256)
                                                                                        value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_254, value_256)
                                                                                    value_258 = local_t2p_l499_e1383f4d52_251
                                                                                    value_259 = value_258
                                                                                value_260 = _roots.keep(value_259)
                                                                    else:
                                                                        pass
                                            value_109()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_261():
                                                nonlocal local_t2p_l488_78b76163f2_102
                                                _stmt_stack.append([])
                                                try:
                                                    value_262 = local_t2p_l487_b0a398fc1c_97.get()
                                                    _stmt_stack[-1].append(value_262)
                                                    value_263 = _Cell(value_262)
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = local_t2p_l488_78b76163f2_102
                                                    value_265 = value_264 + 1.0
                                                    value_266 = _Cell(value_265)
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfNext_284618____f72e68ef71(state, value_263, value_266)
                                                    local_t2p_l488_78b76163f2_102 = value_267
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_261()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_105:
                                if value_105.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l500_93817ce5d7_267 = _roots.bind(_Cell(value_105.value))
                                        with _roots.heap.statement_context:
                                            value_269 = None
                                            try:
                                                try:
                                                    def value_271():
                                                        nonlocal local_t2p_l488_78b76163f2_102
                                                        with _roots.heap.statement_context:
                                                            value_272 = local_t2p_l487_b0a398fc1c_97.get()
                                                            _stmt_stack[-1].append(value_272)
                                                            value_273 = _Cell(value_272)
                                                            _stmt_stack[-1].append(value_273)
                                                            value_274 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_283766____06fd5fbe8f(state, value_273)
                                                    value_271()
                                                except _Thrown as value_270:
                                                    if value_270.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l501_1fb8749e80_274 = _roots.bind(_Cell(value_270.value))
                                                    else:
                                                        raise
                                            except BaseException as value_270:
                                                value_269 = value_270
                                            if not isinstance(value_269, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_269):
                                                        pass
                                                except BaseException as value_270:
                                                    value_269 = value_270
                                            if value_269 is not None:
                                                raise value_269
                                        _stmt_stack.append([])
                                        try:
                                            value_276 = local_t2p_l500_93817ce5d7_267.get()
                                            _stmt_stack[-1].append(value_276)
                                            raise _Thrown("_exception_e18b50ad06c684", value_276, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_105:
                            value_104 = value_105
                        if not isinstance(value_104, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_104):
                                    _stmt_stack.append([])
                                    try:
                                        value_277 = local_t2p_l487_b0a398fc1c_97.get()
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = _Cell(value_277)
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_283766____06fd5fbe8f(state, value_278)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_105:
                                value_104 = value_105
                        if value_104 is not None:
                            raise value_104
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_280 = local_t2p_l477_c38470c0d3_10.get()
                            _stmt_stack[-1].append(value_280)
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281)
                            _stmt_stack[-1].append(value_282)
                            local_t2p_l502_99e128b1e4_282 = value_282
                            _roots.scopes[-1].append(local_t2p_l502_99e128b1e4_282)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_284 = local_t2p_l473_c953517ffb_3.get()
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = local_t2p_l502_99e128b1e4_282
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
                        value_289 = local_t2p_l502_99e128b1e4_282
                        value_290 = value_289
                    value_291 = _roots.keep(value_290)
                raise _Return(value_291)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_292)
                raise _Return(value_292)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17860__43823a890d = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_17860__43823a890d(state, local_t2p_l646_9f9576e58c_0, local_t2p_l647_f7fab69391_1, local_t2p_l648_ad779565a6_2, local_t2p_l649_05842a0753_3, local_t2p_l650_18d74559bc_4, local_t2p_l651_34cfb1359f_5, local_t2p_l652_5894f26a25_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_17860__43823a890d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17860__43823a890d, unit_51fda80c043a, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17860__43823a890d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_17860__43823a890d = True
    with state._heap.frame(state, (local_t2p_l646_9f9576e58c_0, local_t2p_l647_f7fab69391_1, local_t2p_l648_ad779565a6_2, local_t2p_l649_05842a0753_3, local_t2p_l650_18d74559bc_4, local_t2p_l651_34cfb1359f_5, local_t2p_l652_5894f26a25_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l648_ad779565a6_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l653_07b27e793e_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l653_07b27e793e_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("removeWrapper")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_11, value_13, value_18, value_19, value_20)
                _stmt_stack[-1].append(value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l647_f7fab69391_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l649_05842a0753_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_25, value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_35 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(True)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l654_678a640f03_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l654_678a640f03_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l647_f7fab69391_1.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l654_678a640f03_37
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_40, value_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = local_t2p_l654_678a640f03_37
                                value_45 = value_44
                            value_46 = _roots.keep(value_45)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_47)
                return value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_be98dfdaea = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_be98dfdaea(state, local_t2p_l1258_ee2b8dadb8_0, local_t2p_l1259_a8d27df13c_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_be98dfdaea"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_be98dfdaea, unit_11ed6c08da3e, unit_a0a667bbea49, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_be98dfdaea:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_be98dfdaea = True
    with state._heap.frame(state, (local_t2p_l1258_ee2b8dadb8_0, local_t2p_l1259_a8d27df13c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1259_a8d27df13c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1259_a8d27df13c_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1258_ee2b8dadb8_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_239_7ee7c00c6f(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_239_7ee7c00c6f, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_239_7ee7c00c6f), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l1259_a8d27df13c_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1258_ee2b8dadb8_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_068337044a(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_068337044a, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_068337044a), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_57229c061f = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_57229c061f(state, local_t2p_l1262_54f2257155_0, local_t2p_l1263_ded13b6c2a_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_57229c061f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_57229c061f, unit_a28d0c353178, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_57229c061f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_57229c061f = True
    with state._heap.frame(state, (local_t2p_l1262_54f2257155_0, local_t2p_l1263_ded13b6c2a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1263_ded13b6c2a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1263_ded13b6c2a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1262_54f2257155_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1648da102(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1648da102, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_239_e1648da102), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_383022c51c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_253_383022c51c(state, local_t2p_l1419_3bca362783_0, local_t2p_l1420_5cc24457d0_1, local_t2p_l1421_7a7f85c6ff_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_253_383022c51c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_383022c51c, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_383022c51c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_383022c51c = True
    with state._heap.frame(state, (local_t2p_l1419_3bca362783_0, local_t2p_l1420_5cc24457d0_1, local_t2p_l1421_7a7f85c6ff_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1421_7a7f85c6ff_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("reason_25577")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("reason")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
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
                value_10 = local_t2p_l1421_7a7f85c6ff_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1419_3bca362783_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1420_5cc24457d0_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_253_3be686083e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        return value_16(value_19, value_21)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_253_3be686083e, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_253_3be686083e), (state, capture0, capture1,))
                value_22 = _roots.keep(value_16(value_13, value_15))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_23)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_5da4712736 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_253_5da4712736(state, local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, local_t2p_l1430_1111e09a5c_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_253_5da4712736"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_5da4712736, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_5da4712736:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_5da4712736 = True
    with state._heap.frame(state, (local_t2p_l1428_22cf8ad1d7_0, local_t2p_l1429_2adeb15a29_1, local_t2p_l1430_1111e09a5c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1430_1111e09a5c_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1430_1111e09a5c_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1428_22cf8ad1d7_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1429_2adeb15a29_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_253_421de95c25(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_253_421de95c25, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_253_421de95c25), (state, capture0, capture1,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_2becaa70ce = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_263_2becaa70ce(state, local_t2p_l1563_0b31a137e5_0, local_t2p_l1564_e5776ec7dd_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_263_2becaa70ce"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_2becaa70ce, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_2becaa70ce:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_263_2becaa70ce = True
    with state._heap.frame(state, (local_t2p_l1563_0b31a137e5_0, local_t2p_l1564_e5776ec7dd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1564_e5776ec7dd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1564_e5776ec7dd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1564_e5776ec7dd_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1563_0b31a137e5_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0):
                    def invoke(argument1):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_263_f822d4739e(state, capture0, _Cell(argument1))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        return value_14(value_16)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_263_f822d4739e, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_263_f822d4739e), (state, capture0,))
                value_17 = _roots.keep(value_14(value_13))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_5a5af5dd04 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_267_5a5af5dd04(state, local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_267_5a5af5dd04"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_5a5af5dd04, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_5a5af5dd04:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_5a5af5dd04 = True
    with state._heap.frame(state, (local_t2p_l1590_bf43ab69f7_0, local_t2p_l1591_6a01b3a610_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1591_6a01b3a610_1.get()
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2793_30bbd77163 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2793_30bbd77163(state, local_t2p_l1661_52dbb4c987_0, local_t2p_l1662_2eeae88397_1, local_t2p_l1663_6fcafa651f_2, local_t2p_l1664_c9faccc141_3, local_t2p_l1665_b144d6a97b_4, local_t2p_l1666_30135c028e_5, local_t2p_l1667_c06ade3d60_6, local_t2p_l1668_37c393edcf_7, local_t2p_l1669_9d7e7266e5_8, local_t2p_l1670_d1f716a6cc_9, local_t2p_l1671_6371ac42f6_10):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2793_30bbd77163"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2793_30bbd77163, unit_7d0fb497d195
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2793_30bbd77163:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2793_30bbd77163 = True
    with state._heap.frame(state, (local_t2p_l1661_52dbb4c987_0, local_t2p_l1662_2eeae88397_1, local_t2p_l1663_6fcafa651f_2, local_t2p_l1664_c9faccc141_3, local_t2p_l1665_b144d6a97b_4, local_t2p_l1666_30135c028e_5, local_t2p_l1667_c06ade3d60_6, local_t2p_l1668_37c393edcf_7, local_t2p_l1669_9d7e7266e5_8, local_t2p_l1670_d1f716a6cc_9, local_t2p_l1671_6371ac42f6_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1661_52dbb4c987_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1662_2eeae88397_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1663_6fcafa651f_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1664_c9faccc141_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1665_b144d6a97b_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1666_30135c028e_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1667_c06ade3d60_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1671_6371ac42f6_10.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1668_37c393edcf_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1669_9d7e7266e5_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_fn_27932__74a273e3a6(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9128_6397865dcf = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_9128_6397865dcf(state, local_t2p_l1792_aca0c38372_0, local_t2p_l1793_b2f3ee854f_1, local_t2p_l1794_f965f68674_2, local_t2p_l1795_d9fa071600_3, local_t2p_l1796_098da13589_4, local_t2p_l1797_583abe6cce_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_9128_6397865dcf"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9128_6397865dcf, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9128_6397865dcf:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_9128_6397865dcf = True
    with state._heap.frame(state, (local_t2p_l1792_aca0c38372_0, local_t2p_l1793_b2f3ee854f_1, local_t2p_l1794_f965f68674_2, local_t2p_l1795_d9fa071600_3, local_t2p_l1796_098da13589_4, local_t2p_l1797_583abe6cce_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1792_aca0c38372_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1793_b2f3ee854f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1797_583abe6cce_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1794_f965f68674_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1795_d9fa071600_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1796_098da13589_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_fn_9128___43ddff8341(state, value_8, value_10, value_12, value_14, value_16, value_18)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1113_230f6c4004 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1113_230f6c4004(state, local_t2p_l1807_3763327257_0, local_t2p_l1808_8d3b704df6_1, local_t2p_l1809_c7c1522d57_2, local_t2p_l1810_149d83d473_3, local_t2p_l1811_fc8bc43709_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1113_230f6c4004"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1113_230f6c4004, unit_4d00454b338b
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1113_230f6c4004:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1113_230f6c4004 = True
    with state._heap.frame(state, (local_t2p_l1807_3763327257_0, local_t2p_l1808_8d3b704df6_1, local_t2p_l1809_c7c1522d57_2, local_t2p_l1810_149d83d473_3, local_t2p_l1811_fc8bc43709_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1807_3763327257_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1811_fc8bc43709_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1808_8d3b704df6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1809_c7c1522d57_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_fn_11130__217220cc5a(state, value_7, value_9, value_11, value_13)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_c03b211f20 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_c03b211f20(state, local_t2p_l1812_08ddfd15f3_0, local_t2p_l1813_869e7240c7_1, local_t2p_l1814_a6b4e07565_2, local_t2p_l1815_54b1aa7ace_3, local_t2p_l1816_4de8ee08d1_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_c03b211f20"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_c03b211f20, unit_46d50e75275d, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_c03b211f20:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_c03b211f20 = True
    with state._heap.frame(state, (local_t2p_l1812_08ddfd15f3_0, local_t2p_l1813_869e7240c7_1, local_t2p_l1814_a6b4e07565_2, local_t2p_l1815_54b1aa7ace_3, local_t2p_l1816_4de8ee08d1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1816_4de8ee08d1_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1817_f1d8fe27b6_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1817_f1d8fe27b6_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1817_f1d8fe27b6_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "_updateState"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1818_e739cb0fcb_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1818_e739cb0fcb_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1817_f1d8fe27b6_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1818_e739cb0fcb_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1819_a9f6c5765b_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1819_a9f6c5765b_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1819_a9f6c5765b_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1817_f1d8fe27b6_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1818_e739cb0fcb_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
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
                            value_34 = local_t2p_l1815_54b1aa7ace_3.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            def value_36(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn_vendor_cordis_src_fiber_ts_t2p_call_1113_230f6c4004(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_37 = capture0.get()
                                    value_38 = _Cell(value_37)
                                    return value_36(value_38)
                                return _Function(fn_vendor_cordis_src_fiber_ts_t2p_call_1113_230f6c4004, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_call_1113_230f6c4004), (state, capture0,))
                            value_39 = _roots.keep(value_36(value_35))
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_29, value_30, value_31, value_32, value_33, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_42], 1))
                            local_t2p_l1820_ade621eb4f_43 = _roots.bind(_Cell(value_43))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = _roots.keep(local_t2p_l1820_ade621eb4f_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_24, value_26, value_28, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l1816_4de8ee08d1_4.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l1812_08ddfd15f3_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l1813_869e7240c7_1.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1814_a6b4e07565_2.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l1815_54b1aa7ace_3.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_980_0e8564ef6a(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _storage._copy_e18b50ad06c684(value_61, True)
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture2.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture3.get()
                        value_70 = _Cell(value_69)
                        return value_60(value_63, value_66, value_68, value_70)
                    return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_980_0e8564ef6a, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_980_0e8564ef6a), (state, capture0, capture1, capture2, capture3,))
                value_71 = _roots.keep(value_60(value_53, value_55, value_57, value_59))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_51, value_72)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_9dcddb3469 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_9dcddb3469(state, local_t2p_l1826_6cd1953177_0, local_t2p_l1827_f7662526a7_1, local_t2p_l1828_cf725f22ef_2, local_t2p_l1829_2c9532b21a_3, local_t2p_l1830_6c6df83558_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_9dcddb3469"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_9dcddb3469, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_9dcddb3469:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_9dcddb3469 = True
    with state._heap.frame(state, (local_t2p_l1826_6cd1953177_0, local_t2p_l1827_f7662526a7_1, local_t2p_l1828_cf725f22ef_2, local_t2p_l1829_2c9532b21a_3, local_t2p_l1830_6c6df83558_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1830_6c6df83558_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1830_6c6df83558_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1826_6cd1953177_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1827_f7662526a7_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1828_cf725f22ef_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1829_2c9532b21a_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_980_20510b0726(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture3.get()
                        value_30 = _Cell(value_29)
                        return value_20(value_23, value_26, value_28, value_30)
                    return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_980_20510b0726, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_980_20510b0726), (state, capture0, capture1, capture2, capture3,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1161_23fbfe071b = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1161_23fbfe071b(state, local_t2p_l2005_5e6587bdf0_0, local_t2p_l2006_4eeafad773_1, local_t2p_l2007_8fcd3faea7_2, local_t2p_l2008_5f870fe065_3, local_t2p_l2009_f670b30780_4, local_t2p_l2010_212b194a15_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1161_23fbfe071b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1161_23fbfe071b, unit_4d89f1d7a209, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1161_23fbfe071b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1161_23fbfe071b = True
    with state._heap.frame(state, (local_t2p_l2005_5e6587bdf0_0, local_t2p_l2006_4eeafad773_1, local_t2p_l2007_8fcd3faea7_2, local_t2p_l2008_5f870fe065_3, local_t2p_l2009_f670b30780_4, local_t2p_l2010_212b194a15_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2005_5e6587bdf0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2006_4eeafad773_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2010_212b194a15_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2007_8fcd3faea7_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2008_5f870fe065_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2010_212b194a15_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_fn_11610__9140c87716(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_6c3e3bb527 = False
def fn_vendor_cordis_src_fiber_ts_t2p_construct_6c3e3bb527(state, local_t2p_l2143_af3c324277_0, local_t2p_l2144_a848b50348_1, local_t2p_l2145_586903718d_2, local_t2p_l2146_336636d9f4_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_construct_6c3e3bb527"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_6c3e3bb527, unit_4d89f1d7a209, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_6c3e3bb527:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_6c3e3bb527 = True
    with state._heap.frame(state, (local_t2p_l2143_af3c324277_0, local_t2p_l2144_a848b50348_1, local_t2p_l2145_586903718d_2, local_t2p_l2146_336636d9f4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2143_af3c324277_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2144_a848b50348_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2145_586903718d_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2145_586903718d_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2145_586903718d_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(2.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2145_586903718d_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(3.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2145_586903718d_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(4.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2146_336636d9f4_3.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_ctor_6685_8fd4569a38(state, value_6, value_8, value_13, value_18, value_23, value_28, value_33, value_35)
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

_linked_fn_vendor_cordis_src_fiber_ts_CordisError_5_f77cdbbce3 = False
def fn_vendor_cordis_src_fiber_ts_CordisError_5_f77cdbbce3(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_CordisError_5_f77cdbbce3"
    global _linked_fn_vendor_cordis_src_fiber_ts_CordisError_5_f77cdbbce3, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_CordisError_5_f77cdbbce3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_CordisError_5_f77cdbbce3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("CordisError")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(True)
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
