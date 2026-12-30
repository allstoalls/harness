# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463 = False
def fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463"
    global _linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463, unit_232313f05355, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
        _linked_fn_vendor_cordis_src_fiber_ts_emitPluginDis_37d7e36463 = True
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
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_25)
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
                                                    value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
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
                                                    value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_43, value_46)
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
                                                    value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_52)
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
                                                value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_56, value_58, value_60, value_72)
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
                                            value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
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
                                            value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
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
                                            value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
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
                                        value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_118)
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
                        value_126 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_125)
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
                        value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_129, value_130)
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
                                                        value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_140, value_142)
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
                                                                                value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_160, value_164)
                                                                            value_166 = _roots.keep(local_t2p_l53_5fc9cb59f5_157)
                                                                            value_167 = value_166
                                                                        value_168 = _Cell(value_167)
                                                                        _stmt_stack[-1].append(value_168)
                                                                        value_169 = _Cell("callback")
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_170 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_170)
                                                                        value_171 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_154, value_156, value_168, value_169, value_170)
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
                                                                                                    value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_180, value_183)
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
                                                                                                    value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_187, value_189)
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
                                                                                                value_207 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_193, value_195, value_197, value_206)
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
                                                                                        value_216 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_212, value_215)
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
                                                                                        value_222 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_219, value_221)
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
                                                                                                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                                def clone():
                                                                                                    value_238 = capture0.get()
                                                                                                    value_239 = _storage._copy_e18b50ad06c684(value_238, True)
                                                                                                    value_240 = _Cell(value_239)
                                                                                                    return value_237(value_240)
                                                                                                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_5414_01f9a42fa1), (state, capture0,))
                                                                                            value_241 = _roots.keep(value_237(value_236))
                                                                                            value_242 = _Cell(value_241)
                                                                                            _stmt_stack[-1].append(value_242)
                                                                                            value_243 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_230, value_231, value_232, value_233, value_234, value_242)
                                                                                            _stmt_stack[-1].append(value_243)
                                                                                            value_244 = _Cell(value_243)
                                                                                            _stmt_stack[-1].append(value_244)
                                                                                            value_245 = _roots.keep(_Vector([value_244], 1))
                                                                                            local_t2p_l61_2f58a2b6a6_245 = _roots.bind(_Cell(value_245))
                                                                                        value_247 = _roots.keep(local_t2p_l61_2f58a2b6a6_245)
                                                                                        value_248 = value_247
                                                                                    value_249 = _Cell(value_248)
                                                                                    _stmt_stack[-1].append(value_249)
                                                                                    value_250 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_225, value_227, value_229, value_249)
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
                                                                                    value_258 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_256, value_257)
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
                                                                                    value_265 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_261, value_264)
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
                                                                                    value_271 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_268, value_270)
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
                                                                                value_286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_274, value_276, value_278, value_285)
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
                                                    value_294 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_290, value_293)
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
                                                            value_301 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_300)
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
                                        value_306 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_305)
                                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_16825a23a5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_190f2ad0f9 = True
    with state._heap.frame(state, (local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3,)) as _roots:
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
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_5 = local_t2p_l146_e0c98ecf34_0.get()
                                        _stmt_stack[-1].append(value_5)
                                        value_6 = _Cell(value_5)
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = _Cell("ValidationError")
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, value_7)
                                        _stmt_stack[-1].append(value_8)
                                        local_t2p_l150_e87f8ce08f_8 = value_8
                                        _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_8)
                                    with _roots.heap.statement_context:
                                        value_10 = local_t2p_l150_e87f8ce08f_8
                                        value_11 = _Cell(value_10)
                                        _stmt_stack[-1].append(value_11)
                                        value_12 = "normalizePath"
                                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                                        _stmt_stack[-1].append(value_13)
                                        value_14 = _Cell(value_13)
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                                        _stmt_stack[-1].append(value_15)
                                        local_t2p_l151_9fc4f6207a_15 = value_15
                                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_15)
                                    with _roots.heap.statement_context:
                                        value_17 = local_t2p_l150_e87f8ce08f_8
                                        value_18 = _Cell(value_17)
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = local_t2p_l151_9fc4f6207a_15
                                        value_20 = _Cell(value_19)
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                                        _stmt_stack[-1].append(value_21)
                                        local_t2p_l152_3241db987f_21 = value_21
                                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_21)
                                    value_23 = local_t2p_l152_3241db987f_21
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l150_e87f8ce08f_8
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l151_9fc4f6207a_15
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_29 = local_t2p_l149_a3697c3e83_3.get()
                                            value_30 = _Cell(value_29)
                                            value_31 = _Vector([value_30], 1)
                                            local_t2p_l153_32630c5be0_31 = _roots.bind(_Cell(value_31))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_33 = _roots.keep(local_t2p_l153_32630c5be0_31)
                                        value_34 = value_33
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = value_36
                                local_t2p_l154_d6377fcd0c_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l154_d6377fcd0c_37
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = "map"
                                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_40, value_43)
                                _stmt_stack[-1].append(value_44)
                                local_t2p_l155_a896252f35_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l155_a896252f35_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l154_d6377fcd0c_37
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l155_a896252f35_44
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_47, value_49)
                                _stmt_stack[-1].append(value_50)
                                local_t2p_l156_cfe87aebb9_50 = value_50
                                _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_50)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = local_t2p_l156_cfe87aebb9_50
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l154_d6377fcd0c_37
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l155_a896252f35_44
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_58 = _Cell("String")
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(True)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _roots.keep(_Vector([value_61], 1))
                                    local_t2p_l157_50fb04dc1b_62 = _roots.bind(_Cell(value_62))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_64 = _roots.keep(local_t2p_l157_50fb04dc1b_62)
                                value_65 = value_64
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_53, value_55, value_57, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = value_67
                        local_t2p_l158_d72a5b5a82_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l158_d72a5b5a82_68
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = "join"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_71, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l159_6525af1b89_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l159_6525af1b89_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l158_d72a5b5a82_68
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l159_6525af1b89_75
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_78, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l160_dba3228c45_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l160_dba3228c45_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = local_t2p_l160_dba3228c45_81
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = local_t2p_l158_d72a5b5a82_68
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l159_6525af1b89_75
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    with _roots.heap.scope_context:
                        try:
                            value_89 = "."
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                            value_91 = _Cell(value_90)
                            value_92 = _Vector([value_91], 1)
                            local_t2p_l161_56399994a4_92 = _roots.bind(_Cell(value_92))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_94 = _roots.keep(local_t2p_l161_56399994a4_92)
                        value_95 = value_94
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_84, value_86, value_88, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = value_97
                _roots.operands[0].append(value_98)
                return value_98
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_99)
                return value_99
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3(state, local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1, local_t2p_l168_b0cb593167_2, local_t2p_l169_cfb1510321_3, local_t2p_l170_ee05324780_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_1091___e70e157bf3 = True
    with state._heap.frame(state, (local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1, local_t2p_l168_b0cb593167_2, local_t2p_l169_cfb1510321_3, local_t2p_l170_ee05324780_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l170_ee05324780_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("path")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l171_a234491217_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l171_a234491217_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l171_a234491217_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l171_a234491217_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_19)
                        value_18 = value_19
                    else:
                        value_20 = local_t2p_l171_a234491217_9
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("length")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_18 = value_23
                    value_24 = _roots.keep(value_18)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = "  - "
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l170_ee05324780_4.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("message")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_29, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = " (at "
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l166_17780fbaaa_0.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell("ValidationError")
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_43, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l172_329f1406cf_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l172_329f1406cf_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l172_329f1406cf_45
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = "formatPath"
                                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_48, value_51)
                                _stmt_stack[-1].append(value_52)
                                local_t2p_l173_06567c6827_52 = value_52
                                _roots.scopes[-1].append(local_t2p_l173_06567c6827_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l172_329f1406cf_45
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l173_06567c6827_52
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_55, value_57)
                                _stmt_stack[-1].append(value_58)
                                local_t2p_l174_40543aba3e_58 = value_58
                                _roots.scopes[-1].append(local_t2p_l174_40543aba3e_58)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = local_t2p_l174_40543aba3e_58
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l172_329f1406cf_45
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l173_06567c6827_52
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_66 = local_t2p_l170_ee05324780_4.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("path")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _roots.keep(_Vector([value_70], 1))
                                    local_t2p_l175_9a4619eb6b_71 = _roots.bind(_Cell(value_71))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = _roots.keep(local_t2p_l175_9a4619eb6b_71)
                                value_74 = value_73
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_61, value_63, value_65, value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = value_76
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = ")"
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_80, value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_41, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_38, value_87)
                        _stmt_stack[-1].append(value_88)
                        _roots.operands[0].append(value_88)
                        return value_88
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_89 = "  - "
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l170_ee05324780_4.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("message")
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_93, value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = ""
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_98, value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_91, value_103)
                        _stmt_stack[-1].append(value_104)
                        _roots.operands[0].append(value_104)
                        return value_104
                    except (_Return, _Thrown) as _stmt_error:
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
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_105)
                return value_105
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d(state, local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, local_t2p_l228_6a7fb1bc94_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d, unit_11ed6c08da3e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_6ee9c4a01d = True
    with state._heap.frame(state, (local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, local_t2p_l228_6a7fb1bc94_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l226_6c9e9c148d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l228_6a7fb1bc94_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l225_a8efe57cb0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l228_6a7fb1bc94_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l228_6a7fb1bc94_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c(state, local_t2p_l356_bd67c8ae33_0, local_t2p_l357_942e417ea2_1, local_t2p_l358_0a0b7adb78_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c, unit_514c3ba0a3be, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1444_85ba2b6b4c = True
    with state._heap.frame(state, (local_t2p_l356_bd67c8ae33_0, local_t2p_l357_942e417ea2_1, local_t2p_l358_0a0b7adb78_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l356_bd67c8ae33_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l357_942e417ea2_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l358_0a0b7adb78_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_method_14_a924eed1e4(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499(state, local_t2p_l427_7597dba74e_0, local_t2p_l428_bb839307d8_1, local_t2p_l429_566fb868c4_2, local_t2p_l430_688a88d892_3, local_t2p_l431_a3c7a6ae7b_4, local_t2p_l432_a407c87dff_5, local_t2p_l433_9754cc4ce1_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499, unit_5bbac5f8a3a6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_3f2343c499 = True
    with state._heap.frame(state, (local_t2p_l427_7597dba74e_0, local_t2p_l428_bb839307d8_1, local_t2p_l429_566fb868c4_2, local_t2p_l430_688a88d892_3, local_t2p_l431_a3c7a6ae7b_4, local_t2p_l432_a407c87dff_5, local_t2p_l433_9754cc4ce1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l433_9754cc4ce1_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l433_9754cc4ce1_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l427_7597dba74e_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l428_bb839307d8_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l429_566fb868c4_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l430_688a88d892_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l431_a3c7a6ae7b_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l432_a407c87dff_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture3.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture4.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture5.get()
                        value_40 = _Cell(value_39)
                        return value_26(value_29, value_31, value_34, value_36, value_38, value_40)
                    return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_158_01a2e42265), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_41 = _roots.keep(value_26(value_15, value_17, value_19, value_21, value_23, value_25))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_9, value_13, value_42)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106(state, local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_ac73ed8aef22, unit_ce1b27041777, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_14_cc7946e106 = True
    with state._heap.frame(state, (local_t2p_l582_9d7e92cd4c_0, local_t2p_l583_86a49d153c_1, local_t2p_l584_57f02854f9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("oldEpoch")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l585_ac66cdd81c_6 = value_6
                _roots.scopes[-1].append(local_t2p_l585_ac66cdd81c_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l585_ac66cdd81c_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l584_57f02854f9_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("epoch")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("composeError")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("composeError")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_17, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(1.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l582_9d7e92cd4c_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l583_86a49d153c_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l584_57f02854f9_2.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l585_ac66cdd81c_6
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6, argument7):
                                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture1.get()
                                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                                value_45 = _Cell(value_44)
                                value_46 = capture3.get()
                                value_47 = _Cell(value_46)
                                return value_37(value_39, value_42, value_45, value_47)
                            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1487_1395651834), (state, capture0, capture1, capture2, capture3,))
                        value_48 = _roots.keep(value_37(value_30, value_32, value_34, value_36))
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_24, value_25, value_26, value_27, value_28, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l584_57f02854f9_2.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("getOuterStack")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _roots.keep(_Vector([value_51, value_56], 2))
                        local_t2p_l586_d888c7611e_57 = _roots.bind(_Cell(value_57))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l586_d888c7611e_57)
                    value_60 = value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("composeError")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_21, value_23, value_61, value_62, value_63)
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
            try:
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a(state, local_t2p_l639_d53044111a_0, local_t2p_l640_85f8367caa_1, local_t2p_l641_85da2fe7a1_2, local_t2p_l642_998f1173c8_3, local_t2p_l643_9b82357b6d_4, local_t2p_l644_1fb6468999_5, local_t2p_l645_e74e9d1d11_6, local_t2p_l646_9f9576e58c_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a, unit_7d0fb497d195
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a = True
    with state._heap.frame(state, (local_t2p_l639_d53044111a_0, local_t2p_l640_85f8367caa_1, local_t2p_l641_85da2fe7a1_2, local_t2p_l642_998f1173c8_3, local_t2p_l643_9b82357b6d_4, local_t2p_l644_1fb6468999_5, local_t2p_l645_e74e9d1d11_6, local_t2p_l646_9f9576e58c_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l639_d53044111a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l640_85f8367caa_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l641_85da2fe7a1_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l642_998f1173c8_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l646_9f9576e58c_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l643_9b82357b6d_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l644_1fb6468999_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_fn_17430__6fe5c6ac2b(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2(state, local_t2p_l734_5594816b35_0, local_t2p_l735_f2e3b34d93_1, local_t2p_l736_ceda6febf0_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2 = True
    with state._heap.frame(state, (local_t2p_l734_5594816b35_0, local_t2p_l735_f2e3b34d93_1, local_t2p_l736_ceda6febf0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l736_ceda6febf0_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l736_ceda6febf0_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d(state, local_t2p_l871_93477ab4a2_0, local_t2p_l872_b37558516d_1, local_t2p_l873_0f0d041dcc_2, local_t2p_l874_6b05b47c9c_3, local_t2p_l875_a1e9e482e6_4, local_t2p_l876_47a0f54ff9_5, local_t2p_l877_419d30831f_6, local_t2p_l878_8a378dbd45_7, local_t2p_l879_00509f165a_8, local_t2p_l880_52670afae0_9, local_t2p_l881_b4a7eb71be_10, local_t2p_l882_9d551eadc5_11, local_t2p_l883_04753322ef_12, local_t2p_l884_c044311f5f_13):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d, unit_4d00454b338b
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d = True
    with state._heap.frame(state, (local_t2p_l871_93477ab4a2_0, local_t2p_l872_b37558516d_1, local_t2p_l873_0f0d041dcc_2, local_t2p_l874_6b05b47c9c_3, local_t2p_l875_a1e9e482e6_4, local_t2p_l876_47a0f54ff9_5, local_t2p_l877_419d30831f_6, local_t2p_l878_8a378dbd45_7, local_t2p_l879_00509f165a_8, local_t2p_l880_52670afae0_9, local_t2p_l881_b4a7eb71be_10, local_t2p_l882_9d551eadc5_11, local_t2p_l883_04753322ef_12, local_t2p_l884_c044311f5f_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l871_93477ab4a2_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l872_b37558516d_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l873_0f0d041dcc_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l874_6b05b47c9c_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l875_a1e9e482e6_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l876_47a0f54ff9_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l877_419d30831f_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l878_8a378dbd45_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l879_00509f165a_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l880_52670afae0_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l884_c044311f5f_13.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l881_b4a7eb71be_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l882_9d551eadc5_11.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_fn_19615__e7376931d7(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062(state, local_t2p_l956_b36f784e82_0, local_t2p_l957_c869e195b8_1, local_t2p_l958_98f1915cd5_2, local_t2p_l959_2bb5b029e5_3, local_t2p_l960_822107ecc4_4, local_t2p_l961_2d46d8b4ae_5, local_t2p_l962_0bd80b9ec5_6, local_t2p_l963_56f6105e34_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062 = True
    with state._heap.frame(state, (local_t2p_l956_b36f784e82_0, local_t2p_l957_c869e195b8_1, local_t2p_l958_98f1915cd5_2, local_t2p_l959_2bb5b029e5_3, local_t2p_l960_822107ecc4_4, local_t2p_l961_2d46d8b4ae_5, local_t2p_l962_0bd80b9ec5_6, local_t2p_l963_56f6105e34_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l956_b36f784e82_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l957_c869e195b8_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l958_98f1915cd5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l959_2bb5b029e5_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l963_56f6105e34_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l960_822107ecc4_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l961_2d46d8b4ae_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_fn_21354__ea84ffec1d(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853(state, local_t2p_l972_aad8dd7193_0, local_t2p_l973_88efa1536a_1, local_t2p_l974_6c445a6902_2, local_t2p_l975_343ca477a0_3, local_t2p_l976_f1addb610b_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21571__e992d97853 = True
    with state._heap.frame(state, (local_t2p_l972_aad8dd7193_0, local_t2p_l973_88efa1536a_1, local_t2p_l974_6c445a6902_2, local_t2p_l975_343ca477a0_3, local_t2p_l976_f1addb610b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l973_88efa1536a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c(state, local_t2p_l1121_bb05cbfa67_0, local_t2p_l1122_b3c1f89f72_1, local_t2p_l1123_ac5b5e871f_2, local_t2p_l1124_23445257a5_3, local_t2p_l1125_d5b13939e9_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c, unit_11ed6c08da3e, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c = True
    with state._heap.frame(state, (local_t2p_l1121_bb05cbfa67_0, local_t2p_l1122_b3c1f89f72_1, local_t2p_l1123_ac5b5e871f_2, local_t2p_l1124_23445257a5_3, local_t2p_l1125_d5b13939e9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1121_bb05cbfa67_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1125_d5b13939e9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1122_b3c1f89f72_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1123_ac5b5e871f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1125_d5b13939e9_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b(state, local_t2p_l1213_2ffbcadcdd_0, local_t2p_l1214_d0c12f42cc_1, local_t2p_l1215_3a5ab4ce02_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b, unit_5bbac5f8a3a6, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2294_81837a676b = True
    with state._heap.frame(state, (local_t2p_l1213_2ffbcadcdd_0, local_t2p_l1214_d0c12f42cc_1, local_t2p_l1215_3a5ab4ce02_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1213_2ffbcadcdd_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1214_d0c12f42cc_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1215_3a5ab4ce02_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_method_22_3cd80c4562(state, value_5, value_7, value_12)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6(state, local_t2p_l1216_857f50a0c3_0, local_t2p_l1217_1b81d688bf_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6 = True
    with state._heap.frame(state, (local_t2p_l1216_857f50a0c3_0, local_t2p_l1217_1b81d688bf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("epoch")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l1218_4fbac1cb27_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1218_4fbac1cb27_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = ""
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1217_1b81d688bf_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("_revision")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = ""
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_18, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_11, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_27 = _Cell("Object")
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(True)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l1219_c8cb06d6da_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l1219_c8cb06d6da_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l1219_c8cb06d6da_29
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = "keys"
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l1220_2a7be5cfb2_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l1220_2a7be5cfb2_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l1219_c8cb06d6da_29
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l1220_2a7be5cfb2_36
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                _stmt_stack[-1].append(value_42)
                                local_t2p_l1221_e72ebc42ad_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l1221_e72ebc42ad_42)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = local_t2p_l1221_e72ebc42ad_42
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l1219_c8cb06d6da_29
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l1220_2a7be5cfb2_36
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l1217_1b81d688bf_1.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("inject")
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _roots.keep(_Vector([value_54], 1))
                                    local_t2p_l1222_94c6521933_55 = _roots.bind(_Cell(value_55))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = _roots.keep(local_t2p_l1222_94c6521933_55)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l1223_4ef665522d_63 = _roots.bind(_Cell(value_63))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l1223_4ef665522d_63.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(0.0)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_66, value_67)
                        local_t2p_l1224_64b0c2da61_68 = value_68
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_70 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_72 = local_t2p_l1224_64b0c2da61_68
                                            value_73 = value_72 >= 0.0
                                            value_74 = value_73
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_74:
                                            break
                                        try:
                                            def value_75():
                                                nonlocal local_t2p_l1224_64b0c2da61_68
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_76 = local_t2p_l1223_4ef665522d_63.get()
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = local_t2p_l1224_64b0c2da61_68
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_77, value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_81)
                                                        local_t2p_l1225_5f46dc2204_82 = value_82
                                                    with _roots.heap.statement_context:
                                                        value_84 = _Cell("impl")
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = _Cell(False)
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_84, value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        local_t2p_l1226_e7e65226d2_86 = value_86
                                                        _roots.scopes[-1].append(local_t2p_l1226_e7e65226d2_86)
                                                    with _roots.heap.statement_context:
                                                        value_88 = local_t2p_l1226_e7e65226d2_86
                                                        value_89 = _Cell(value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = local_t2p_l1217_1b81d688bf_1.get()
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell("_store")
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = _Cell(value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = local_t2p_l1225_5f46dc2204_82
                                                        value_96 = value_95
                                                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_94, value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_100)
                                                    with _roots.heap.statement_context:
                                                        value_102 = local_t2p_l1226_e7e65226d2_86
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = _Cell(value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_105)
                                                        value_107 = not (value_106)
                                                        value_108 = value_107
                                                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_110)
                                                        if value_111:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_112 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb.get()
                                                                            _stmt_stack[-1].append(value_112)
                                                                            value_113 = _Cell(value_112)
                                                                            _stmt_stack[-1].append(value_113)
                                                                            value_114 = _Cell("INACTIVE")
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_113, value_114)
                                                                            _stmt_stack[-1].append(value_115)
                                                                            local_t2p_l1227_ef2c531b43_115 = value_115
                                                                            _roots.scopes[-1].append(local_t2p_l1227_ef2c531b43_115)
                                                                        with _roots.heap.statement_context:
                                                                            value_117 = local_t2p_l1218_4fbac1cb27_5.get()
                                                                            _stmt_stack[-1].append(value_117)
                                                                            value_118 = _Cell(value_117)
                                                                            _stmt_stack[-1].append(value_118)
                                                                            value_119 = local_t2p_l1227_ef2c531b43_115
                                                                            value_120 = _Cell(value_119)
                                                                            _stmt_stack[-1].append(value_120)
                                                                            value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_118, value_120)
                                                                        value_122 = local_t2p_l1227_ef2c531b43_115
                                                                        value_123 = value_122
                                                                    value_124 = _roots.keep(value_123)
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_125 = local_t2p_l1218_4fbac1cb27_5.get()
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = _Cell(value_125)
                                                                    _stmt_stack[-1].append(value_126)
                                                                    value_127 = _Cell("epoch")
                                                                    _stmt_stack[-1].append(value_127)
                                                                    value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_126, value_127)
                                                                    _stmt_stack[-1].append(value_128)
                                                                    local_t2p_l1228_8a8582b8d4_128 = value_128
                                                                    _roots.scopes[-1].append(local_t2p_l1228_8a8582b8d4_128)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_130 = local_t2p_l1228_8a8582b8d4_128
                                                                        value_131 = _Cell(value_130)
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = ":"
                                                                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = _Cell(value_133)
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = local_t2p_l1226_e7e65226d2_86
                                                                        value_136 = _Cell(value_135)
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = _Cell(value_137)
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell("uid")
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_138, value_139)
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = _Cell(value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_134, value_141)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = _Cell(value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_131, value_143)
                                                                        _stmt_stack[-1].append(value_144)
                                                                        local_t2p_l1229_d26f282504_144 = value_144
                                                                        _roots.scopes[-1].append(local_t2p_l1229_d26f282504_144)
                                                                    with _roots.heap.statement_context:
                                                                        value_146 = local_t2p_l1218_4fbac1cb27_5.get()
                                                                        _stmt_stack[-1].append(value_146)
                                                                        value_147 = _Cell(value_146)
                                                                        _stmt_stack[-1].append(value_147)
                                                                        value_148 = local_t2p_l1229_d26f282504_144
                                                                        value_149 = _Cell(value_148)
                                                                        _stmt_stack[-1].append(value_149)
                                                                        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_147, value_149)
                                                                    value_151 = local_t2p_l1229_d26f282504_144
                                                                    value_152 = value_151
                                                                value_153 = _roots.keep(value_152)
                                                            value_154 = _roots.keep(value_153)
                                            value_75()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_155():
                                                nonlocal local_t2p_l1224_64b0c2da61_68
                                                _stmt_stack.append([])
                                                try:
                                                    value_156 = local_t2p_l1223_4ef665522d_63.get()
                                                    _stmt_stack[-1].append(value_156)
                                                    value_157 = _Cell(value_156)
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = local_t2p_l1224_64b0c2da61_68
                                                    value_159 = value_158 + 1.0
                                                    value_160 = _Cell(value_159)
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_157, value_160)
                                                    local_t2p_l1224_64b0c2da61_68 = value_161
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_155()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_71:
                                if value_71.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1230_61b738fa33_161 = _roots.bind(_Cell(value_71.value))
                                        with _roots.heap.statement_context:
                                            value_163 = None
                                            try:
                                                try:
                                                    def value_165():
                                                        nonlocal local_t2p_l1224_64b0c2da61_68
                                                        with _roots.heap.statement_context:
                                                            value_166 = local_t2p_l1223_4ef665522d_63.get()
                                                            _stmt_stack[-1].append(value_166)
                                                            value_167 = _Cell(value_166)
                                                            _stmt_stack[-1].append(value_167)
                                                            value_168 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_167)
                                                    value_165()
                                                except _Thrown as value_164:
                                                    if value_164.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1231_ab187d4a51_168 = _roots.bind(_Cell(value_164.value))
                                                    else:
                                                        raise
                                            except BaseException as value_164:
                                                value_163 = value_164
                                            if not isinstance(value_163, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_163):
                                                        pass
                                                except BaseException as value_164:
                                                    value_163 = value_164
                                            if value_163 is not None:
                                                raise value_163
                                        _stmt_stack.append([])
                                        try:
                                            value_170 = local_t2p_l1230_61b738fa33_161.get()
                                            _stmt_stack[-1].append(value_170)
                                            raise _Thrown("_exception_e18b50ad06c684", value_170, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_71:
                            value_70 = value_71
                        if not isinstance(value_70, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_70):
                                    _stmt_stack.append([])
                                    try:
                                        value_171 = local_t2p_l1223_4ef665522d_63.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_172)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_71:
                                value_70 = value_71
                        if value_70 is not None:
                            raise value_70
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_174 = local_t2p_l1217_1b81d688bf_1.get()
                        local_t2p_l1232_a20fc405fc_174 = value_174
                        _roots.scopes[-1].append(local_t2p_l1232_a20fc405fc_174)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l1232_a20fc405fc_174
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = "_setEpoch"
                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_177, value_180)
                        _stmt_stack[-1].append(value_181)
                        local_t2p_l1233_02930c609c_181 = value_181
                        _roots.scopes[-1].append(local_t2p_l1233_02930c609c_181)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l1232_a20fc405fc_174
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l1233_02930c609c_181
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_184, value_186)
                        _stmt_stack[-1].append(value_187)
                        local_t2p_l1234_31d2410eb2_187 = value_187
                        _roots.scopes[-1].append(local_t2p_l1234_31d2410eb2_187)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = local_t2p_l1234_31d2410eb2_187
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = local_t2p_l1232_a20fc405fc_174
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = local_t2p_l1233_02930c609c_181
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_195 = local_t2p_l1218_4fbac1cb27_5.get()
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = _roots.keep(_Vector([value_198], 1))
                            local_t2p_l1235_32a929953e_199 = _roots.bind(_Cell(value_199))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_201 = _roots.keep(local_t2p_l1235_32a929953e_199)
                        value_202 = value_201
                    value_203 = _Cell(value_202)
                    _stmt_stack[-1].append(value_203)
                    value_204 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_190, value_192, value_194, value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = value_204
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_206)
                raise _Return(value_206)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2(state, local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2, unit_232313f05355, unit_4d89f1d7a209, unit_5af20307eeeb, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_016cc89be2 = True
    with state._heap.frame(state, (local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("oldEpoch")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1272_9f2f24446b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1272_9f2f24446b_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1272_9f2f24446b_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1270_8ea8a6f395_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("_runner")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("epoch")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1271_b9456dd8da_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1272_9f2f24446b_6
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_20, value_24)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                if value_29:
                    try:
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_30)
                        return value_30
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
                value_31 = local_t2p_l1270_8ea8a6f395_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("_error")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                if value_36:
                    try:
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_37)
                        return value_37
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
                        value_38 = local_t2p_l1270_8ea8a6f395_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("_runner")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l1273_f9a4ae6046_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l1273_f9a4ae6046_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = "epoch"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        local_t2p_l1274_8901729a71_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l1274_8901729a71_44)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_46 = local_t2p_l1271_b9456dd8da_2.get()
                            local_t2p_l1275_9115866005_46 = value_46
                            _roots.scopes[-1].append(local_t2p_l1275_9115866005_46)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l1273_f9a4ae6046_41
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l1274_8901729a71_44
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l1275_9115866005_46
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
                        value_56 = local_t2p_l1275_9115866005_46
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
                value_59 = local_t2p_l1270_8ea8a6f395_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("inertia")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                if value_64:
                    try:
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_65)
                        return value_65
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
                        value_66 = local_t2p_l1270_8ea8a6f395_1.get()
                        local_t2p_l1276_43936b19d9_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l1276_43936b19d9_66)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l1276_43936b19d9_66
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = "_updateState"
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_69, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l1277_94638e1996_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l1277_94638e1996_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l1276_43936b19d9_66
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l1277_94638e1996_73
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_76, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l1278_68996767a6_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l1278_68996767a6_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = local_t2p_l1278_68996767a6_79
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = local_t2p_l1276_43936b19d9_66
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = local_t2p_l1277_94638e1996_73
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = _Cell("")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(0.0)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell("")
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(True)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l1269_3d3f5a42c0_0.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l1270_8ea8a6f395_1.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l1271_b9456dd8da_2.get()
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = local_t2p_l1272_9f2f24446b_6
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            def value_100(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2391_9bb641cae0(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_101 = capture0.get()
                                    value_102 = _Cell(value_101)
                                    value_103 = capture1.get()
                                    value_104 = _storage._copy_e18b50ad06c684(value_103, True)
                                    value_105 = _Cell(value_104)
                                    value_106 = capture2.get()
                                    value_107 = _storage._copy_e18b50ad06c684(value_106, True)
                                    value_108 = _Cell(value_107)
                                    value_109 = capture3.get()
                                    value_110 = _Cell(value_109)
                                    return value_100(value_102, value_105, value_108, value_110)
                                return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2391_9bb641cae0, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_call_2391_9bb641cae0), (state, capture0, capture1, capture2, capture3,))
                            value_111 = _roots.keep(value_100(value_93, value_95, value_97, value_99))
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_87, value_88, value_89, value_90, value_91, value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _roots.keep(_Vector([value_114], 1))
                            local_t2p_l1279_3218deda96_115 = _roots.bind(_Cell(value_115))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_117 = _roots.keep(local_t2p_l1279_3218deda96_115)
                        value_118 = value_117
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_82, value_84, value_86, value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = value_120
            except (_Return, _Thrown) as _stmt_error:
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
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_122)
                return value_122
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069(state, local_t2p_l1373_3dd7f02064_0, local_t2p_l1374_66dc219c2c_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069, unit_46d50e75275d, unit_514c3ba0a3be, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_39bca5e069 = True
    with state._heap.frame(state, (local_t2p_l1373_3dd7f02064_0, local_t2p_l1374_66dc219c2c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1374_66dc219c2c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1374_66dc219c2c_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1373_3dd7f02064_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_255_bc533a4c9e), (state, capture0,))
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
                        value_18 = local_t2p_l1374_66dc219c2c_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1373_3dd7f02064_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_255_164cb60a32), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6(state, local_t2p_l1385_7ba36f6e3a_0, local_t2p_l1386_3afbee3b07_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6, unit_7d0fb497d195, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6 = True
    with state._heap.frame(state, (local_t2p_l1385_7ba36f6e3a_0, local_t2p_l1386_3afbee3b07_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1386_3afbee3b07_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("reason_25976")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1386_3afbee3b07_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1386_3afbee3b07_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1385_7ba36f6e3a_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_255_7b4714bffd), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f(state, local_t2p_l1433_0edc1c16a8_0, local_t2p_l1434_1598aff987_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_5ad2868f3f = True
    with state._heap.frame(state, (local_t2p_l1433_0edc1c16a8_0, local_t2p_l1434_1598aff987_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1434_1598aff987_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("impl_25665")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1434_1598aff987_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1434_1598aff987_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1433_0edc1c16a8_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_255_291f68de27), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4(state, local_t2p_l1510_6138a3bfe8_0, local_t2p_l1511_ccf4a2c3c8_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4, unit_7d0fb497d195, unit_978244ecfe9e, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2b8b18b9c4 = True
    with state._heap.frame(state, (local_t2p_l1510_6138a3bfe8_0, local_t2p_l1511_ccf4a2c3c8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1511_ccf4a2c3c8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1511_ccf4a2c3c8_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1510_6138a3bfe8_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_b9e9b53701), (state, capture0,))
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
                        value_18 = local_t2p_l1511_ccf4a2c3c8_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1510_6138a3bfe8_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_265_ba00f8912b), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5(state, local_t2p_l1544_fd520a9449_0, local_t2p_l1545_5900c977cb_1, local_t2p_l1546_4e29da307b_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5, unit_11ed6c08da3e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_42cc6520c5 = True
    with state._heap.frame(state, (local_t2p_l1544_fd520a9449_0, local_t2p_l1545_5900c977cb_1, local_t2p_l1546_4e29da307b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1546_4e29da307b_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1544_fd520a9449_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1545_5900c977cb_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _Cell(value_14)
                        return value_10(value_13, value_15)
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a), (state, capture0, capture1,))
                value_16 = _roots.keep(value_10(value_7, value_9))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_5, value_17, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8(state, local_t2p_l1655_2e621b3027_0, local_t2p_l1656_22616d5f26_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8, unit_4d00454b338b, unit_5af20307eeeb, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_9ce57895f8 = True
    with state._heap.frame(state, (local_t2p_l1655_2e621b3027_0, local_t2p_l1656_22616d5f26_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1656_22616d5f26_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1656_22616d5f26_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1655_2e621b3027_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_265_a43998ed55), (state, capture0,))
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
                        value_18 = local_t2p_l1656_22616d5f26_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1655_2e621b3027_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a(state, local_t2p_l1664_c9faccc141_0, local_t2p_l1665_b144d6a97b_1, local_t2p_l1666_30135c028e_2, local_t2p_l1667_c06ade3d60_3, local_t2p_l1668_37c393edcf_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a, unit_ac73ed8aef22
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a = True
    with state._heap.frame(state, (local_t2p_l1664_c9faccc141_0, local_t2p_l1665_b144d6a97b_1, local_t2p_l1666_30135c028e_2, local_t2p_l1667_c06ade3d60_3, local_t2p_l1668_37c393edcf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1668_37c393edcf_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("dependents")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("size")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318(state, local_t2p_l1674_9f13339adc_0, local_t2p_l1675_fb8b5f4f14_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_73e301235121, unit_7b3fe7ddb961, unit_a0a667bbea49, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318 = True
    with state._heap.frame(state, (local_t2p_l1674_9f13339adc_0, local_t2p_l1675_fb8b5f4f14_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1675_fb8b5f4f14_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l1676_cd24b91367_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_7 = _roots.keep(local_t2p_l1676_cd24b91367_5)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = local_t2p_l1675_fb8b5f4f14_1.get()
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell("provisions")
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_8, value_15)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_17 = _roots.keep(local_t2p_l1676_cd24b91367_5)
                            value_18 = value_17
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1677_ab66f141b7_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1677_ab66f141b7_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1677_ab66f141b7_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "some"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1678_c6eacc41ab_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1678_c6eacc41ab_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1677_ab66f141b7_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l1678_c6eacc41ab_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l1679_46fe852cfd_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l1679_46fe852cfd_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l1679_46fe852cfd_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l1677_ab66f141b7_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l1678_c6eacc41ab_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = _Cell("")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(1.0)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("")
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(False)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(True)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l1674_9f13339adc_0.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            def value_48(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_49 = capture0.get()
                                    value_50 = _Cell(value_49)
                                    return value_48(value_50)
                                return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7), (state, capture0,))
                            value_51 = _roots.keep(value_48(value_47))
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_41, value_42, value_43, value_44, value_45, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _roots.keep(_Vector([value_54], 1))
                            local_t2p_l1680_abe991f14e_55 = _roots.bind(_Cell(value_55))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_57 = _roots.keep(local_t2p_l1680_abe991f14e_55)
                        value_58 = value_57
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l1675_fb8b5f4f14_1.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l1674_9f13339adc_0.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0):
                    def invoke(argument1):
                        return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df(state, capture0, _Cell(argument1))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _Cell(value_69)
                        return value_68(value_70)
                    return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_265_feec9612df), (state, capture0,))
                value_71 = _roots.keep(value_68(value_67))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_65, value_72)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a(state, local_t2p_l1701_d334225e2d_0, local_t2p_l1702_81478edeba_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a, unit_11ed6c08da3e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_aeed2ca39a = True
    with state._heap.frame(state, (local_t2p_l1701_d334225e2d_0, local_t2p_l1702_81478edeba_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1702_81478edeba_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1701_d334225e2d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3(state, local_t2p_l1705_ce9486d568_0, local_t2p_l1706_072e590982_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_65f402abb3 = True
    with state._heap.frame(state, (local_t2p_l1705_ce9486d568_0, local_t2p_l1706_072e590982_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1706_072e590982_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1707_3c87365ab9_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1707_3c87365ab9_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = "_execution"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l1708_1a9188ee38_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1708_1a9188ee38_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = _Cell("undefined")
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(True)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_10, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l1709_3be538cd91_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1709_3be538cd91_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1707_3c87365ab9_5
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1708_1a9188ee38_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1709_3be538cd91_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l1709_3be538cd91_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1706_072e590982_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1705_ce9486d568_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_758fe2e318), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2(state, local_t2p_l1712_3c4a552f24_0, local_t2p_l1713_0e73cc2573_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2, unit_7d0fb497d195, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6a474302b2 = True
    with state._heap.frame(state, (local_t2p_l1712_3c4a552f24_0, local_t2p_l1713_0e73cc2573_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1713_0e73cc2573_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1713_0e73cc2573_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("_execution")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1713_0e73cc2573_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1712_3c4a552f24_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_async_265_63a2807c48), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741(state, local_t2p_l1795_d9fa071600_0, local_t2p_l1796_098da13589_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741, unit_2f3b6f3333d2, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_ef3299d741 = True
    with state._heap.frame(state, (local_t2p_l1795_d9fa071600_0, local_t2p_l1796_098da13589_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1796_098da13589_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("fiber_28889")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1796_098da13589_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1796_098da13589_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1795_d9fa071600_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_288_356ccc3d09), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f(state, local_t2p_l1976_c970d5e38d_0, local_t2p_l1977_65456ad143_1, local_t2p_l1978_833417d2ba_2, local_t2p_l1979_35e71cff7b_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11099__129289d77f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1976_c970d5e38d_0, local_t2p_l1977_65456ad143_1, local_t2p_l1978_833417d2ba_2, local_t2p_l1979_35e71cff7b_3, _leaf_result))

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36(state, local_t2p_l2001_7ef093e21e_0, local_t2p_l2002_46b133a14b_1, local_t2p_l2003_7af383778a_2, local_t2p_l2004_c38ca3cb0f_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36, unit_2f3b6f3333d2, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_1d3c003e36 = True
    with state._heap.frame(state, (local_t2p_l2001_7ef093e21e_0, local_t2p_l2002_46b133a14b_1, local_t2p_l2003_7af383778a_2, local_t2p_l2004_c38ca3cb0f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2004_c38ca3cb0f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2004_c38ca3cb0f_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("inertia")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2004_c38ca3cb0f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2001_7ef093e21e_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2002_46b133a14b_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2003_7af383778a_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_23(value_26, value_29, value_31)
                    return _Function(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0, invoke, clone, state._function_code(unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_async_103_84691675b0), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_18, value_20, value_22))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78(state, local_t2p_l2063_eb7db15486_0, local_t2p_l2064_4787004fb5_1, local_t2p_l2065_f818bd569b_2, local_t2p_l2066_d5a66c5a64_3) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78, unit_5af20307eeeb, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78 = True
    with state._heap.frame(state, (local_t2p_l2063_eb7db15486_0, local_t2p_l2064_4787004fb5_1, local_t2p_l2065_f818bd569b_2, local_t2p_l2066_d5a66c5a64_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2066_d5a66c5a64_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l2067_d8eca857ac_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2067_d8eca857ac_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = "_disposed"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        local_t2p_l2068_5377bab668_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2068_5377bab668_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_12 = True
                            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                            local_t2p_l2069_8a3b829e20_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l2069_8a3b829e20_13)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l2067_d8eca857ac_7
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l2068_5377bab668_10
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l2069_8a3b829e20_13
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(True)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_16, value_18, value_20, value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_23 = local_t2p_l2069_8a3b829e20_13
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
                value_26 = local_t2p_l2066_d5a66c5a64_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2063_eb7db15486_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l2064_4787004fb5_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l2065_f818bd569b_2.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture2.get()
                        value_42 = _Cell(value_41)
                        return value_34(value_37, value_40, value_42)
                    return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_103_bee8ed6455), (state, capture0, capture1, capture2,))
                value_43 = _roots.keep(value_34(value_29, value_31, value_33))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_44)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b = False
def fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b(state, local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6, local_t2p_l2145_586903718d_7):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_5b13a77dc822, unit_5bbac5f8a3a6, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_ac73ed8aef22, unit_adc6ddd27694, unit_d79bc5f7d0bd, unit_dcd72f028c34, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_7210_ab59a3994b = True
    with state._heap.frame(state, (local_t2p_l2138_70ba8f31e4_0, local_t2p_l2139_af7692fc3a_1, local_t2p_l2140_a332380b36_2, local_t2p_l2141_f343ed8047_3, local_t2p_l2142_9ddc4df635_4, local_t2p_l2143_af3c324277_5, local_t2p_l2144_a848b50348_6, local_t2p_l2145_586903718d_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("parent")
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2140_a332380b36_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_10, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("inject")
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2142_9ddc4df635_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_16, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("runtime")
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2143_af3c324277_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_22, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("id")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_28, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("ctx")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_34, value_35, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("config")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_40, value_41, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("state")
                _stmt_stack[-1].append(value_47)
                value_48 = 0.0
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_46, value_47, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("dispose")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_53, value_54, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("committed")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_59, value_60, value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("provisions")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("Set")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                with _roots.heap.scope_context:
                    try:
                        value_71 = _Vector([], 0)
                        local_t2p_l2146_336636d9f4_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l2146_336636d9f4_71)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_70, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_65, value_66, value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("inertia")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_80, value_81, value_83)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("_hooks")
                _stmt_stack[-1].append(value_87)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_88 = _Cell("Object")
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(True)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_88, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l2147_f4b405b5bc_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l2147_f4b405b5bc_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l2147_f4b405b5bc_90
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = "create"
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_93, value_96)
                        _stmt_stack[-1].append(value_97)
                        local_t2p_l2148_b0c31e9121_97 = value_97
                        _roots.scopes[-1].append(local_t2p_l2148_b0c31e9121_97)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l2147_f4b405b5bc_90
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l2148_b0c31e9121_97
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_100, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l2149_7e8e6a5ec7_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l2149_7e8e6a5ec7_103)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_105 = local_t2p_l2149_7e8e6a5ec7_103
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = local_t2p_l2147_f4b405b5bc_90
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = local_t2p_l2148_b0c31e9121_97
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    with _roots.heap.scope_context:
                        try:
                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_112 = _Cell(value_111)
                            value_113 = _Vector([value_112], 1)
                            local_t2p_l2150_67249b4711_113 = _roots.bind(_Cell(value_113))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = _roots.keep(local_t2p_l2150_67249b4711_113)
                        value_116 = value_115
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_106, value_108, value_110, value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = value_118
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_86, value_87, value_120)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_122 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell("_disposables")
                _stmt_stack[-1].append(value_124)
                value_125 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("DisposableList")
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("DisposableList")
                _stmt_stack[-1].append(value_128)
                value_129 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_126, value_127, value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                with _roots.heap.scope_context:
                    try:
                        value_131 = _Vector([], 0)
                        local_t2p_l2151_c22b369a8e_131 = _roots.bind(_Cell(value_131))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_133 = _roots.keep(local_t2p_l2151_c22b369a8e_131)
                    value_134 = value_133
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_130, value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_123, value_124, value_137)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("context")
                _stmt_stack[-1].append(value_141)
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_140, value_141, value_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("_error")
                _stmt_stack[-1].append(value_147)
                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_146, value_147, value_149)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_151 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("_disposed")
                _stmt_stack[-1].append(value_153)
                value_154 = False
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_152, value_153, value_156)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_158 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell("_execution")
                _stmt_stack[-1].append(value_160)
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_159, value_160, value_162)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_164 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("_revision")
                _stmt_stack[-1].append(value_166)
                value_167 = 0.0
                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_167,))
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_165, value_166, value_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("_configRevision")
                _stmt_stack[-1].append(value_173)
                value_174 = 0.0
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_174,))
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_172, value_173, value_176)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_178 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("_effectiveConfig")
                _stmt_stack[-1].append(value_180)
                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_179, value_180, value_182)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_184 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("_runner")
                _stmt_stack[-1].append(value_186)
                value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_185, value_186, value_188)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_190 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("_store")
                _stmt_stack[-1].append(value_192)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_193 = _Cell("Object")
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(True)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_193, value_194)
                        _stmt_stack[-1].append(value_195)
                        local_t2p_l2152_c7ee8a98fe_195 = value_195
                        _roots.scopes[-1].append(local_t2p_l2152_c7ee8a98fe_195)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_197 = local_t2p_l2152_c7ee8a98fe_195
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = "create"
                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_198, value_201)
                        _stmt_stack[-1].append(value_202)
                        local_t2p_l2153_4c8d611b52_202 = value_202
                        _roots.scopes[-1].append(local_t2p_l2153_4c8d611b52_202)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_204 = local_t2p_l2152_c7ee8a98fe_195
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = local_t2p_l2153_4c8d611b52_202
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_205, value_207)
                        _stmt_stack[-1].append(value_208)
                        local_t2p_l2154_e34bf3a406_208 = value_208
                        _roots.scopes[-1].append(local_t2p_l2154_e34bf3a406_208)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_210 = local_t2p_l2154_e34bf3a406_208
                    value_211 = _Cell(value_210)
                    _stmt_stack[-1].append(value_211)
                    value_212 = local_t2p_l2152_c7ee8a98fe_195
                    value_213 = _Cell(value_212)
                    _stmt_stack[-1].append(value_213)
                    value_214 = local_t2p_l2153_4c8d611b52_202
                    value_215 = _Cell(value_214)
                    _stmt_stack[-1].append(value_215)
                    with _roots.heap.scope_context:
                        try:
                            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_217 = _Cell(value_216)
                            value_218 = _Vector([value_217], 1)
                            local_t2p_l2155_4d58ccb075_218 = _roots.bind(_Cell(value_218))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_220 = _roots.keep(local_t2p_l2155_4d58ccb075_218)
                        value_221 = value_220
                    value_222 = _Cell(value_221)
                    _stmt_stack[-1].append(value_222)
                    value_223 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_211, value_213, value_215, value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = value_223
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_191, value_192, value_225)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_227 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("_release")
                _stmt_stack[-1].append(value_229)
                value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_228, value_229, value_231)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_233 = _Cell("collect")
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(False)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_233, value_234)
                _stmt_stack[-1].append(value_235)
                local_t2p_l2156_3417de69d5_235 = value_235
                _roots.scopes[-1].append(local_t2p_l2156_3417de69d5_235)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_237 = local_t2p_l2139_af7692fc3a_1.get()
                        local_t2p_l2157_93a8b1c3f5_237 = value_237
                        _roots.scopes[-1].append(local_t2p_l2157_93a8b1c3f5_237)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_239 = "config"
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                        local_t2p_l2158_8e8c6bef3e_240 = value_240
                        _roots.scopes[-1].append(local_t2p_l2158_8e8c6bef3e_240)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_242 = local_t2p_l2141_f343ed8047_3.get()
                            local_t2p_l2159_dafe2c5c42_242 = value_242
                            _roots.scopes[-1].append(local_t2p_l2159_dafe2c5c42_242)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_244 = local_t2p_l2157_93a8b1c3f5_237
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = local_t2p_l2158_8e8c6bef3e_240
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = local_t2p_l2159_dafe2c5c42_242
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(True)
                            _stmt_stack[-1].append(value_250)
                            value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_245, value_247, value_249, value_250)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_252 = local_t2p_l2159_dafe2c5c42_242
                        value_253 = value_252
                    value_254 = _roots.keep(value_253)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_255 = local_t2p_l2156_3417de69d5_235
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell("collect")
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(1.0)
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell("")
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(False)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(True)
                _stmt_stack[-1].append(value_261)
                value_262 = local_t2p_l2138_70ba8f31e4_0.get()
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = local_t2p_l2139_af7692fc3a_1.get()
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                def value_266(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_267 = capture0.get()
                        value_268 = _Cell(value_267)
                        value_269 = capture1.get()
                        value_270 = _storage._copy_e18b50ad06c684(value_269, True)
                        value_271 = _Cell(value_270)
                        return value_266(value_268, value_271)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_call_9445_7261af7a17), (state, capture0, capture1,))
                value_272 = _roots.keep(value_266(value_263, value_265))
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_257, value_258, value_259, value_260, value_261, value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_256, value_275)
            except (_Return, _Thrown) as _stmt_error:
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
                value_277 = local_t2p_l2143_af3c324277_5.get()
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_278)
                if value_279:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_280 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2160_492c193f66_280 = value_280
                                _roots.scopes[-1].append(local_t2p_l2160_492c193f66_280)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_282 = "id"
                                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                                local_t2p_l2161_f4c16a19cc_283 = value_283
                                _roots.scopes[-1].append(local_t2p_l2161_f4c16a19cc_283)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_285 = local_t2p_l2140_a332380b36_2.get()
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = _Cell(value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = _Cell("registry")
                                    _stmt_stack[-1].append(value_287)
                                    value_288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_286, value_287)
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = _Cell(value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = _Cell("counter")
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_289, value_290)
                                    _stmt_stack[-1].append(value_291)
                                    local_t2p_l2162_9f7c4d84a0_291 = value_291
                                    _roots.scopes[-1].append(local_t2p_l2162_9f7c4d84a0_291)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_293 = local_t2p_l2160_492c193f66_280
                                    value_294 = _Cell(value_293)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = local_t2p_l2161_f4c16a19cc_283
                                    value_296 = _Cell(value_295)
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = local_t2p_l2162_9f7c4d84a0_291
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell(True)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_294, value_296, value_298, value_299)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_301 = local_t2p_l2162_9f7c4d84a0_291
                                value_302 = value_301
                            value_303 = _roots.keep(value_302)
                    except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                value_304 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2163_6d3055cabd_304 = value_304
                                _roots.scopes[-1].append(local_t2p_l2163_6d3055cabd_304)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_306 = "ctx"
                                value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                                local_t2p_l2164_d42d538b08_307 = value_307
                                _roots.scopes[-1].append(local_t2p_l2164_d42d538b08_307)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_309 = local_t2p_l2139_af7692fc3a_1.get()
                                            local_t2p_l2165_2db45e4e8b_309 = _roots.bind(_Cell(value_309))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_311 = "context"
                                            value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                                            local_t2p_l2166_d0676de4a1_312 = _roots.bind(_Cell(value_312))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_314():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_315 = local_t2p_l2140_a332380b36_2.get()
                                                            local_t2p_l2167_87c3888e67_315 = value_315
                                                            _roots.scopes[-1].append(local_t2p_l2167_87c3888e67_315)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_317 = local_t2p_l2167_87c3888e67_315
                                                            value_318 = _Cell(value_317)
                                                            _stmt_stack[-1].append(value_318)
                                                            value_319 = "extend"
                                                            value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                                                            _stmt_stack[-1].append(value_320)
                                                            value_321 = _Cell(value_320)
                                                            _stmt_stack[-1].append(value_321)
                                                            value_322 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_318, value_321)
                                                            _stmt_stack[-1].append(value_322)
                                                            local_t2p_l2168_ed4a0afd03_322 = value_322
                                                            _roots.scopes[-1].append(local_t2p_l2168_ed4a0afd03_322)
                                                        with _roots.heap.statement_context:
                                                            value_324 = local_t2p_l2167_87c3888e67_315
                                                            value_325 = _Cell(value_324)
                                                            _stmt_stack[-1].append(value_325)
                                                            value_326 = local_t2p_l2168_ed4a0afd03_322
                                                            value_327 = _Cell(value_326)
                                                            _stmt_stack[-1].append(value_327)
                                                            value_328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_325, value_327)
                                                            _stmt_stack[-1].append(value_328)
                                                            local_t2p_l2169_c902aa9eac_328 = value_328
                                                            _roots.scopes[-1].append(local_t2p_l2169_c902aa9eac_328)
                                                        value_330 = local_t2p_l2169_c902aa9eac_328
                                                        value_331 = _Cell(value_330)
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = local_t2p_l2167_87c3888e67_315
                                                        value_333 = _Cell(value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = local_t2p_l2168_ed4a0afd03_322
                                                        value_335 = _Cell(value_334)
                                                        _stmt_stack[-1].append(value_335)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_336 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                        _stmt_stack[-1].append(value_336)
                                                                        local_t2p_l2170_7df8a7419c_336 = value_336
                                                                        _roots.scopes[-1].append(local_t2p_l2170_7df8a7419c_336)
                                                                    with _roots.heap.statement_context:
                                                                        value_338 = local_t2p_l2170_7df8a7419c_336
                                                                        value_339 = _Cell(value_338)
                                                                        _stmt_stack[-1].append(value_339)
                                                                        value_340 = _Cell("fiber")
                                                                        _stmt_stack[-1].append(value_340)
                                                                        value_341 = local_t2p_l2139_af7692fc3a_1.get()
                                                                        _stmt_stack[-1].append(value_341)
                                                                        value_342 = _Cell(value_341)
                                                                        _stmt_stack[-1].append(value_342)
                                                                        value_343 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_339, value_340, value_342)
                                                                    value_344 = local_t2p_l2170_7df8a7419c_336
                                                                    value_345 = value_344
                                                                value_346 = _Cell(value_345)
                                                                _stmt_stack[-1].append(value_346)
                                                                value_347 = _roots.keep(_Vector([value_346], 1))
                                                                local_t2p_l2171_ce8cce2c40_347 = _roots.bind(_Cell(value_347))
                                                            value_349 = _roots.keep(local_t2p_l2171_ce8cce2c40_347)
                                                            value_350 = value_349
                                                        value_351 = _Cell(value_350)
                                                        _stmt_stack[-1].append(value_351)
                                                        value_352 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_331, value_333, value_335, value_351)
                                                        _stmt_stack[-1].append(value_352)
                                                        value_353 = value_352
                                                    local_t2p_l2172_eb77ed1e84_353 = value_353
                                                    _roots.scopes[-1].append(local_t2p_l2172_eb77ed1e84_353)
                                                _stmt_stack.append([])
                                                try:
                                                    value_355 = local_t2p_l2165_2db45e4e8b_309.get()
                                                    _stmt_stack[-1].append(value_355)
                                                    value_356 = _Cell(value_355)
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = local_t2p_l2166_d0676de4a1_312.get()
                                                    _stmt_stack[-1].append(value_357)
                                                    value_358 = _Cell(value_357)
                                                    _stmt_stack[-1].append(value_358)
                                                    value_359 = local_t2p_l2172_eb77ed1e84_353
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
                                                value_363 = local_t2p_l2172_eb77ed1e84_353
                                                value_364 = value_363
                                            return value_364
                                        value_365 = _roots.keep(value_314())
                                        value_366 = value_365
                                    local_t2p_l2173_c718be7f16_366 = value_366
                                    _roots.scopes[-1].append(local_t2p_l2173_c718be7f16_366)
                                _stmt_stack.append([])
                                try:
                                    value_368 = local_t2p_l2163_6d3055cabd_304
                                    value_369 = _Cell(value_368)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = local_t2p_l2164_d42d538b08_307
                                    value_371 = _Cell(value_370)
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = local_t2p_l2173_c718be7f16_366
                                    value_373 = _Cell(value_372)
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = _Cell(True)
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_369, value_371, value_373, value_374)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_376 = local_t2p_l2173_c718be7f16_366
                                value_377 = value_376
                            value_378 = _roots.keep(value_377)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_379 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2174_e12d54565e_379 = value_379
                                _roots.scopes[-1].append(local_t2p_l2174_e12d54565e_379)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_381 = "_runner"
                                value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                local_t2p_l2175_b072bcca05_382 = value_382
                                _roots.scopes[-1].append(local_t2p_l2175_b072bcca05_382)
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
                                            value_384 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_384)
                                            local_t2p_l2176_62e1e9d264_384 = value_384
                                            _roots.scopes[-1].append(local_t2p_l2176_62e1e9d264_384)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_386 = local_t2p_l2176_62e1e9d264_384
                                            value_387 = _Cell(value_386)
                                            _stmt_stack[-1].append(value_387)
                                            value_388 = _Cell("epoch")
                                            _stmt_stack[-1].append(value_388)
                                            value_389 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb.get()
                                            _stmt_stack[-1].append(value_389)
                                            value_390 = _Cell(value_389)
                                            _stmt_stack[-1].append(value_390)
                                            value_391 = _Cell("INACTIVE")
                                            _stmt_stack[-1].append(value_391)
                                            value_392 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_390, value_391)
                                            _stmt_stack[-1].append(value_392)
                                            value_393 = _Cell(value_392)
                                            _stmt_stack[-1].append(value_393)
                                            value_394 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_387, value_388, value_393)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_395 = local_t2p_l2176_62e1e9d264_384
                                            value_396 = _Cell(value_395)
                                            _stmt_stack[-1].append(value_396)
                                            value_397 = _Cell("getOuterStack")
                                            _stmt_stack[-1].append(value_397)
                                            value_398 = local_t2p_l2144_a848b50348_6.get()
                                            _stmt_stack[-1].append(value_398)
                                            value_399 = _Cell(value_398)
                                            _stmt_stack[-1].append(value_399)
                                            value_400 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_396, value_397, value_399)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_401 = local_t2p_l2176_62e1e9d264_384
                                            value_402 = _Cell(value_401)
                                            _stmt_stack[-1].append(value_402)
                                            value_403 = _Cell("execute")
                                            _stmt_stack[-1].append(value_403)
                                            value_404 = _Cell("execute")
                                            _stmt_stack[-1].append(value_404)
                                            value_405 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_405)
                                            value_406 = _Cell("")
                                            _stmt_stack[-1].append(value_406)
                                            value_407 = _Cell(True)
                                            _stmt_stack[-1].append(value_407)
                                            value_408 = _Cell(True)
                                            _stmt_stack[-1].append(value_408)
                                            value_409 = local_t2p_l2138_70ba8f31e4_0.get()
                                            _stmt_stack[-1].append(value_409)
                                            value_410 = _Cell(value_409)
                                            _stmt_stack[-1].append(value_410)
                                            value_411 = local_t2p_l2143_af3c324277_5.get()
                                            _stmt_stack[-1].append(value_411)
                                            value_412 = _Cell(value_411)
                                            _stmt_stack[-1].append(value_412)
                                            def value_413(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_414 = capture0.get()
                                                    value_415 = _Cell(value_414)
                                                    value_416 = capture1.get()
                                                    value_417 = _storage._copy_e18b50ad06c684(value_416, True)
                                                    value_418 = _Cell(value_417)
                                                    return value_413(value_415, value_418)
                                                return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_9728_e9629b6173), (state, capture0, capture1,))
                                            value_419 = _roots.keep(value_413(value_410, value_412))
                                            value_420 = _Cell(value_419)
                                            _stmt_stack[-1].append(value_420)
                                            value_421 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_404, value_405, value_406, value_407, value_408, value_420)
                                            _stmt_stack[-1].append(value_421)
                                            value_422 = _Cell(value_421)
                                            _stmt_stack[-1].append(value_422)
                                            value_423 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_402, value_403, value_422)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_424 = local_t2p_l2176_62e1e9d264_384
                                            value_425 = _Cell(value_424)
                                            _stmt_stack[-1].append(value_425)
                                            value_426 = _Cell("collect")
                                            _stmt_stack[-1].append(value_426)
                                            value_427 = local_t2p_l2156_3417de69d5_235
                                            value_428 = _Cell(value_427)
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428)
                                            _stmt_stack[-1].append(value_429)
                                            value_430 = _Cell(value_429)
                                            _stmt_stack[-1].append(value_430)
                                            value_431 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_425, value_426, value_430)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_432 = local_t2p_l2176_62e1e9d264_384
                                        value_433 = value_432
                                    local_t2p_l2177_1529e6bfb8_433 = value_433
                                    _roots.scopes[-1].append(local_t2p_l2177_1529e6bfb8_433)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_435 = local_t2p_l2174_e12d54565e_379
                                    value_436 = _Cell(value_435)
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = local_t2p_l2175_b072bcca05_382
                                    value_438 = _Cell(value_437)
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = local_t2p_l2177_1529e6bfb8_433
                                    value_440 = _Cell(value_439)
                                    _stmt_stack[-1].append(value_440)
                                    value_441 = _Cell(True)
                                    _stmt_stack[-1].append(value_441)
                                    value_442 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_436, value_438, value_440, value_441)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_443 = local_t2p_l2177_1529e6bfb8_433
                                value_444 = value_443
                            value_445 = _roots.keep(value_444)
                    except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                value_446 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2178_38b58ab1e0_446 = value_446
                                _roots.scopes[-1].append(local_t2p_l2178_38b58ab1e0_446)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_448 = "dispose"
                                value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_448,))
                                local_t2p_l2179_f924bfa8a1_449 = value_449
                                _roots.scopes[-1].append(local_t2p_l2179_f924bfa8a1_449)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_451 = local_t2p_l2140_a332380b36_2.get()
                                            _stmt_stack[-1].append(value_451)
                                            value_452 = _Cell(value_451)
                                            _stmt_stack[-1].append(value_452)
                                            value_453 = _Cell("fiber")
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_452, value_453)
                                            _stmt_stack[-1].append(value_454)
                                            local_t2p_l2180_de97ee5f90_454 = value_454
                                            _roots.scopes[-1].append(local_t2p_l2180_de97ee5f90_454)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_456 = local_t2p_l2180_de97ee5f90_454
                                            value_457 = _Cell(value_456)
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = "effect"
                                            value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_458,))
                                            _stmt_stack[-1].append(value_459)
                                            value_460 = _Cell(value_459)
                                            _stmt_stack[-1].append(value_460)
                                            value_461 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_457, value_460)
                                            _stmt_stack[-1].append(value_461)
                                            local_t2p_l2181_74553be107_461 = value_461
                                            _roots.scopes[-1].append(local_t2p_l2181_74553be107_461)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_463 = local_t2p_l2180_de97ee5f90_454
                                            value_464 = _Cell(value_463)
                                            _stmt_stack[-1].append(value_464)
                                            value_465 = local_t2p_l2181_74553be107_461
                                            value_466 = _Cell(value_465)
                                            _stmt_stack[-1].append(value_466)
                                            value_467 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_464, value_466)
                                            _stmt_stack[-1].append(value_467)
                                            local_t2p_l2182_0f3b409b9e_467 = value_467
                                            _roots.scopes[-1].append(local_t2p_l2182_0f3b409b9e_467)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_469 = local_t2p_l2182_0f3b409b9e_467
                                        value_470 = _Cell(value_469)
                                        _stmt_stack[-1].append(value_470)
                                        value_471 = local_t2p_l2180_de97ee5f90_454
                                        value_472 = _Cell(value_471)
                                        _stmt_stack[-1].append(value_472)
                                        value_473 = local_t2p_l2181_74553be107_461
                                        value_474 = _Cell(value_473)
                                        _stmt_stack[-1].append(value_474)
                                        def value_475():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_476 = _Cell("")
                                                    _stmt_stack[-1].append(value_476)
                                                    value_477 = _Cell(0.0)
                                                    _stmt_stack[-1].append(value_477)
                                                    value_478 = _Cell("")
                                                    _stmt_stack[-1].append(value_478)
                                                    value_479 = _Cell(False)
                                                    _stmt_stack[-1].append(value_479)
                                                    value_480 = _Cell(True)
                                                    _stmt_stack[-1].append(value_480)
                                                    value_481 = local_t2p_l2138_70ba8f31e4_0.get()
                                                    _stmt_stack[-1].append(value_481)
                                                    value_482 = _Cell(value_481)
                                                    _stmt_stack[-1].append(value_482)
                                                    value_483 = local_t2p_l2139_af7692fc3a_1.get()
                                                    _stmt_stack[-1].append(value_483)
                                                    value_484 = _Cell(value_483)
                                                    _stmt_stack[-1].append(value_484)
                                                    value_485 = local_t2p_l2143_af3c324277_5.get()
                                                    _stmt_stack[-1].append(value_485)
                                                    value_486 = _Cell(value_485)
                                                    _stmt_stack[-1].append(value_486)
                                                    def value_487(capture0, capture1, capture2):
                                                        def invoke(argument3, argument4, argument5, argument6):
                                                            return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                        def clone():
                                                            value_488 = capture0.get()
                                                            value_489 = _Cell(value_488)
                                                            value_490 = capture1.get()
                                                            value_491 = _storage._copy_e18b50ad06c684(value_490, True)
                                                            value_492 = _Cell(value_491)
                                                            value_493 = capture2.get()
                                                            value_494 = _storage._copy_e18b50ad06c684(value_493, True)
                                                            value_495 = _Cell(value_494)
                                                            return value_487(value_489, value_492, value_495)
                                                        return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1033_6ea2886cf8), (state, capture0, capture1, capture2,))
                                                    value_496 = _roots.keep(value_487(value_482, value_484, value_486))
                                                    value_497 = _Cell(value_496)
                                                    _stmt_stack[-1].append(value_497)
                                                    value_498 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_476, value_477, value_478, value_479, value_480, value_497)
                                                    _stmt_stack[-1].append(value_498)
                                                    value_499 = _Cell(value_498)
                                                    _stmt_stack[-1].append(value_499)
                                                    value_500 = "ctx.use()"
                                                    value_501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_500,))
                                                    _stmt_stack[-1].append(value_501)
                                                    value_502 = _Cell(value_501)
                                                    _stmt_stack[-1].append(value_502)
                                                    value_503 = _roots.keep(_Vector([value_499, value_502], 2))
                                                    local_t2p_l2183_8bc93859a1_503 = _roots.bind(_Cell(value_503))
                                                value_505 = _roots.keep(local_t2p_l2183_8bc93859a1_503)
                                                value_506 = value_505
                                            return value_506
                                        value_507 = _roots.keep(value_475())
                                        value_508 = _Cell(value_507)
                                        _stmt_stack[-1].append(value_508)
                                        value_509 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_470, value_472, value_474, value_508)
                                        _stmt_stack[-1].append(value_509)
                                        value_510 = value_509
                                    local_t2p_l2184_9f42a4bd69_510 = value_510
                                    _roots.scopes[-1].append(local_t2p_l2184_9f42a4bd69_510)
                                _stmt_stack.append([])
                                try:
                                    value_512 = local_t2p_l2178_38b58ab1e0_446
                                    value_513 = _Cell(value_512)
                                    _stmt_stack[-1].append(value_513)
                                    value_514 = local_t2p_l2179_f924bfa8a1_449
                                    value_515 = _Cell(value_514)
                                    _stmt_stack[-1].append(value_515)
                                    value_516 = local_t2p_l2184_9f42a4bd69_510
                                    value_517 = _Cell(value_516)
                                    _stmt_stack[-1].append(value_517)
                                    value_518 = _Cell(True)
                                    _stmt_stack[-1].append(value_518)
                                    value_519 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_513, value_515, value_517, value_518)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_520 = local_t2p_l2184_9f42a4bd69_510
                                value_521 = value_520
                            value_522 = _roots.keep(value_521)
                    with _roots.heap.statement_context:
                        value_523 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_525 = local_t2p_l2139_af7692fc3a_1.get()
                                            _stmt_stack[-1].append(value_525)
                                            value_526 = _Cell(value_525)
                                            _stmt_stack[-1].append(value_526)
                                            value_527 = _Cell("context")
                                            _stmt_stack[-1].append(value_527)
                                            value_528 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_526, value_527)
                                            _stmt_stack[-1].append(value_528)
                                            local_t2p_l2185_58c475bb7c_528 = value_528
                                            _roots.scopes[-1].append(local_t2p_l2185_58c475bb7c_528)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_530 = local_t2p_l2185_58c475bb7c_528
                                            value_531 = _Cell(value_530)
                                            _stmt_stack[-1].append(value_531)
                                            value_532 = "emit"
                                            value_533 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_532,))
                                            _stmt_stack[-1].append(value_533)
                                            value_534 = _Cell(value_533)
                                            _stmt_stack[-1].append(value_534)
                                            value_535 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_531, value_534)
                                            _stmt_stack[-1].append(value_535)
                                            local_t2p_l2186_5ac137252b_535 = value_535
                                            _roots.scopes[-1].append(local_t2p_l2186_5ac137252b_535)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_537 = local_t2p_l2185_58c475bb7c_528
                                            value_538 = _Cell(value_537)
                                            _stmt_stack[-1].append(value_538)
                                            value_539 = local_t2p_l2186_5ac137252b_535
                                            value_540 = _Cell(value_539)
                                            _stmt_stack[-1].append(value_540)
                                            value_541 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_538, value_540)
                                            _stmt_stack[-1].append(value_541)
                                            local_t2p_l2187_98a3ab2c70_541 = value_541
                                            _roots.scopes[-1].append(local_t2p_l2187_98a3ab2c70_541)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_543 = local_t2p_l2187_98a3ab2c70_541
                                        value_544 = _Cell(value_543)
                                        _stmt_stack[-1].append(value_544)
                                        value_545 = local_t2p_l2185_58c475bb7c_528
                                        value_546 = _Cell(value_545)
                                        _stmt_stack[-1].append(value_546)
                                        value_547 = local_t2p_l2186_5ac137252b_535
                                        value_548 = _Cell(value_547)
                                        _stmt_stack[-1].append(value_548)
                                        def value_549():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_550 = "internal/plugin"
                                                    value_551 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_550,))
                                                    value_552 = _Cell(value_551)
                                                    value_553 = local_t2p_l2139_af7692fc3a_1.get()
                                                    value_554 = _Cell(value_553)
                                                    value_555 = _Vector([value_552, value_554], 2)
                                                    local_t2p_l2188_503b36c4b5_555 = _roots.bind(_Cell(value_555))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_557 = _roots.keep(local_t2p_l2188_503b36c4b5_555)
                                                value_558 = value_557
                                            return value_558
                                        value_559 = _roots.keep(value_549())
                                        value_560 = _Cell(value_559)
                                        _stmt_stack[-1].append(value_560)
                                        value_561 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_544, value_546, value_548, value_560)
                                        _stmt_stack[-1].append(value_561)
                                        value_562 = value_561
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_524:
                                if value_524.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2189_c95ce782d4_562 = _roots.bind(_Cell(value_524.value))
                                        with _roots.heap.statement_context:
                                            def value_564():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_565 = _Cell("Promise")
                                                                        _stmt_stack[-1].append(value_565)
                                                                        value_566 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_566)
                                                                        value_567 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_565, value_566)
                                                                        _stmt_stack[-1].append(value_567)
                                                                        local_t2p_l2190_68946f6079_567 = value_567
                                                                        _roots.scopes[-1].append(local_t2p_l2190_68946f6079_567)
                                                                    with _roots.heap.statement_context:
                                                                        value_569 = local_t2p_l2190_68946f6079_567
                                                                        value_570 = _Cell(value_569)
                                                                        _stmt_stack[-1].append(value_570)
                                                                        value_571 = "resolve"
                                                                        value_572 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_571,))
                                                                        _stmt_stack[-1].append(value_572)
                                                                        value_573 = _Cell(value_572)
                                                                        _stmt_stack[-1].append(value_573)
                                                                        value_574 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_570, value_573)
                                                                        _stmt_stack[-1].append(value_574)
                                                                        local_t2p_l2191_fdd3f9dae6_574 = value_574
                                                                        _roots.scopes[-1].append(local_t2p_l2191_fdd3f9dae6_574)
                                                                    with _roots.heap.statement_context:
                                                                        value_576 = local_t2p_l2190_68946f6079_567
                                                                        value_577 = _Cell(value_576)
                                                                        _stmt_stack[-1].append(value_577)
                                                                        value_578 = local_t2p_l2191_fdd3f9dae6_574
                                                                        value_579 = _Cell(value_578)
                                                                        _stmt_stack[-1].append(value_579)
                                                                        value_580 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_577, value_579)
                                                                        _stmt_stack[-1].append(value_580)
                                                                        local_t2p_l2192_5d1ef80db9_580 = value_580
                                                                        _roots.scopes[-1].append(local_t2p_l2192_5d1ef80db9_580)
                                                                    value_582 = local_t2p_l2192_5d1ef80db9_580
                                                                    value_583 = _Cell(value_582)
                                                                    _stmt_stack[-1].append(value_583)
                                                                    value_584 = local_t2p_l2190_68946f6079_567
                                                                    value_585 = _Cell(value_584)
                                                                    _stmt_stack[-1].append(value_585)
                                                                    value_586 = local_t2p_l2191_fdd3f9dae6_574
                                                                    value_587 = _Cell(value_586)
                                                                    _stmt_stack[-1].append(value_587)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_588 = local_t2p_l2139_af7692fc3a_1.get()
                                                                                    local_t2p_l2193_ac1846a32d_588 = value_588
                                                                                    _roots.scopes[-1].append(local_t2p_l2193_ac1846a32d_588)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_590 = local_t2p_l2193_ac1846a32d_588
                                                                                    value_591 = _Cell(value_590)
                                                                                    _stmt_stack[-1].append(value_591)
                                                                                    value_592 = "dispose"
                                                                                    value_593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_592,))
                                                                                    _stmt_stack[-1].append(value_593)
                                                                                    value_594 = _Cell(value_593)
                                                                                    _stmt_stack[-1].append(value_594)
                                                                                    value_595 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_591, value_594)
                                                                                    _stmt_stack[-1].append(value_595)
                                                                                    local_t2p_l2194_af407fae4f_595 = value_595
                                                                                    _roots.scopes[-1].append(local_t2p_l2194_af407fae4f_595)
                                                                                with _roots.heap.statement_context:
                                                                                    value_597 = local_t2p_l2193_ac1846a32d_588
                                                                                    value_598 = _Cell(value_597)
                                                                                    _stmt_stack[-1].append(value_598)
                                                                                    value_599 = local_t2p_l2194_af407fae4f_595
                                                                                    value_600 = _Cell(value_599)
                                                                                    _stmt_stack[-1].append(value_600)
                                                                                    value_601 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_598, value_600)
                                                                                    _stmt_stack[-1].append(value_601)
                                                                                    local_t2p_l2195_c3c4fc91dd_601 = value_601
                                                                                    _roots.scopes[-1].append(local_t2p_l2195_c3c4fc91dd_601)
                                                                                value_603 = local_t2p_l2195_c3c4fc91dd_601
                                                                                value_604 = _Cell(value_603)
                                                                                _stmt_stack[-1].append(value_604)
                                                                                value_605 = local_t2p_l2193_ac1846a32d_588
                                                                                value_606 = _Cell(value_605)
                                                                                _stmt_stack[-1].append(value_606)
                                                                                value_607 = local_t2p_l2194_af407fae4f_595
                                                                                value_608 = _Cell(value_607)
                                                                                _stmt_stack[-1].append(value_608)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_609 = _Vector([], 0)
                                                                                        local_t2p_l2196_3c6419624f_609 = _roots.bind(_Cell(value_609))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_611 = _roots.keep(local_t2p_l2196_3c6419624f_609)
                                                                                    value_612 = value_611
                                                                                value_613 = _Cell(value_612)
                                                                                _stmt_stack[-1].append(value_613)
                                                                                value_614 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_604, value_606, value_608, value_613)
                                                                                _stmt_stack[-1].append(value_614)
                                                                                value_615 = value_614
                                                                            value_616 = _Cell(value_615)
                                                                            _stmt_stack[-1].append(value_616)
                                                                            value_617 = _roots.keep(_Vector([value_616], 1))
                                                                            local_t2p_l2197_874d0bf6f4_617 = _roots.bind(_Cell(value_617))
                                                                        value_619 = _roots.keep(local_t2p_l2197_874d0bf6f4_617)
                                                                        value_620 = value_619
                                                                    value_621 = _Cell(value_620)
                                                                    _stmt_stack[-1].append(value_621)
                                                                    value_622 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_583, value_585, value_587, value_621)
                                                                    _stmt_stack[-1].append(value_622)
                                                                    value_623 = value_622
                                                                local_t2p_l2198_0cc618c779_623 = value_623
                                                                _roots.scopes[-1].append(local_t2p_l2198_0cc618c779_623)
                                                            with _roots.heap.statement_context:
                                                                value_625 = local_t2p_l2198_0cc618c779_623
                                                                value_626 = _Cell(value_625)
                                                                _stmt_stack[-1].append(value_626)
                                                                value_627 = "catch"
                                                                value_628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_627,))
                                                                _stmt_stack[-1].append(value_628)
                                                                value_629 = _Cell(value_628)
                                                                _stmt_stack[-1].append(value_629)
                                                                value_630 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_626, value_629)
                                                                _stmt_stack[-1].append(value_630)
                                                                local_t2p_l2199_cf8cf7ed6a_630 = value_630
                                                                _roots.scopes[-1].append(local_t2p_l2199_cf8cf7ed6a_630)
                                                            with _roots.heap.statement_context:
                                                                value_632 = local_t2p_l2198_0cc618c779_623
                                                                value_633 = _Cell(value_632)
                                                                _stmt_stack[-1].append(value_633)
                                                                value_634 = local_t2p_l2199_cf8cf7ed6a_630
                                                                value_635 = _Cell(value_634)
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_633, value_635)
                                                                _stmt_stack[-1].append(value_636)
                                                                local_t2p_l2200_6ccf5f0f22_636 = value_636
                                                                _roots.scopes[-1].append(local_t2p_l2200_6ccf5f0f22_636)
                                                            value_638 = local_t2p_l2200_6ccf5f0f22_636
                                                            value_639 = _Cell(value_638)
                                                            _stmt_stack[-1].append(value_639)
                                                            value_640 = local_t2p_l2198_0cc618c779_623
                                                            value_641 = _Cell(value_640)
                                                            _stmt_stack[-1].append(value_641)
                                                            value_642 = local_t2p_l2199_cf8cf7ed6a_630
                                                            value_643 = _Cell(value_642)
                                                            _stmt_stack[-1].append(value_643)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_644 = _Cell("")
                                                                    _stmt_stack[-1].append(value_644)
                                                                    value_645 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_645)
                                                                    value_646 = _Cell("")
                                                                    _stmt_stack[-1].append(value_646)
                                                                    value_647 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_647)
                                                                    value_648 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_648)
                                                                    value_649 = local_t2p_l2138_70ba8f31e4_0.get()
                                                                    _stmt_stack[-1].append(value_649)
                                                                    value_650 = _Cell(value_649)
                                                                    _stmt_stack[-1].append(value_650)
                                                                    value_651 = local_t2p_l2139_af7692fc3a_1.get()
                                                                    _stmt_stack[-1].append(value_651)
                                                                    value_652 = _Cell(value_651)
                                                                    _stmt_stack[-1].append(value_652)
                                                                    def value_653(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_654 = capture0.get()
                                                                            value_655 = _Cell(value_654)
                                                                            value_656 = capture1.get()
                                                                            value_657 = _storage._copy_e18b50ad06c684(value_656, True)
                                                                            value_658 = _Cell(value_657)
                                                                            return value_653(value_655, value_658)
                                                                        return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1157_0c09d1dab0), (state, capture0, capture1,))
                                                                    value_659 = _roots.keep(value_653(value_650, value_652))
                                                                    value_660 = _Cell(value_659)
                                                                    _stmt_stack[-1].append(value_660)
                                                                    value_661 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_644, value_645, value_646, value_647, value_648, value_660)
                                                                    _stmt_stack[-1].append(value_661)
                                                                    value_662 = _Cell(value_661)
                                                                    _stmt_stack[-1].append(value_662)
                                                                    value_663 = _roots.keep(_Vector([value_662], 1))
                                                                    local_t2p_l2201_f1a41e2beb_663 = _roots.bind(_Cell(value_663))
                                                                value_665 = _roots.keep(local_t2p_l2201_f1a41e2beb_663)
                                                                value_666 = value_665
                                                            value_667 = _Cell(value_666)
                                                            _stmt_stack[-1].append(value_667)
                                                            value_668 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_639, value_641, value_643, value_667)
                                                            _stmt_stack[-1].append(value_668)
                                                            value_669 = value_668
                                                    value_670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_670)
                                                    value_671 = value_670
                                                return value_671
                                            value_672 = _roots.keep(value_564())
                                        _stmt_stack.append([])
                                        try:
                                            value_673 = local_t2p_l2189_c95ce782d4_562.get()
                                            _stmt_stack[-1].append(value_673)
                                            raise _Thrown("_exception_e18b50ad06c684", value_673, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_524:
                            value_523 = value_524
                        if not isinstance(value_523, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_523):
                                    pass
                            except BaseException as value_524:
                                value_523 = value_524
                        if value_523 is not None:
                            raise value_523
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_674 = local_t2p_l2139_af7692fc3a_1.get()
                                _stmt_stack[-1].append(value_674)
                                value_675 = _Cell(value_674)
                                _stmt_stack[-1].append(value_675)
                                value_676 = _Cell("isDisposed")
                                _stmt_stack[-1].append(value_676)
                                value_677 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_675, value_676)
                                _stmt_stack[-1].append(value_677)
                                value_678 = _Cell(value_677)
                                _stmt_stack[-1].append(value_678)
                                value_679 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_678)
                                value_680 = not (value_679)
                                value_681 = value_680
                                value_682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_681,))
                                _stmt_stack[-1].append(value_682)
                                local_t2p_l2202_b1dbdc3107_682 = value_682
                                _roots.scopes[-1].append(local_t2p_l2202_b1dbdc3107_682)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_684 = local_t2p_l2202_b1dbdc3107_682
                            value_685 = _Cell(value_684)
                            _stmt_stack[-1].append(value_685)
                            value_686 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_685)
                            if value_686:
                                value_688 = local_t2p_l2140_a332380b36_2.get()
                                _stmt_stack[-1].append(value_688)
                                value_689 = _Cell(value_688)
                                _stmt_stack[-1].append(value_689)
                                value_690 = _Cell("fiber")
                                _stmt_stack[-1].append(value_690)
                                value_691 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_689, value_690)
                                _stmt_stack[-1].append(value_691)
                                value_692 = _Cell(value_691)
                                _stmt_stack[-1].append(value_692)
                                value_693 = _Cell("isLive")
                                _stmt_stack[-1].append(value_693)
                                value_694 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_692, value_693)
                                _stmt_stack[-1].append(value_694)
                                value_687 = value_694
                            else:
                                value_695 = local_t2p_l2202_b1dbdc3107_682
                                value_687 = value_695
                            value_696 = _roots.keep(value_687)
                        value_697 = _Cell(value_696)
                        _stmt_stack[-1].append(value_697)
                        value_698 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_697)
                        if value_698:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_699():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_700 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_700)
                                                    value_701 = _Cell(True)
                                                    _stmt_stack[-1].append(value_701)
                                                    value_702 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_700, value_701)
                                                    _stmt_stack[-1].append(value_702)
                                                    local_t2p_l2203_03124d8564_702 = value_702
                                                    _roots.scopes[-1].append(local_t2p_l2203_03124d8564_702)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_704 = local_t2p_l2203_03124d8564_702
                                                    value_705 = _Cell(value_704)
                                                    _stmt_stack[-1].append(value_705)
                                                    value_706 = "keys"
                                                    value_707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_706,))
                                                    _stmt_stack[-1].append(value_707)
                                                    value_708 = _Cell(value_707)
                                                    _stmt_stack[-1].append(value_708)
                                                    value_709 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_705, value_708)
                                                    _stmt_stack[-1].append(value_709)
                                                    local_t2p_l2204_b1cee2ea92_709 = value_709
                                                    _roots.scopes[-1].append(local_t2p_l2204_b1cee2ea92_709)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_711 = local_t2p_l2203_03124d8564_702
                                                    value_712 = _Cell(value_711)
                                                    _stmt_stack[-1].append(value_712)
                                                    value_713 = local_t2p_l2204_b1cee2ea92_709
                                                    value_714 = _Cell(value_713)
                                                    _stmt_stack[-1].append(value_714)
                                                    value_715 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_712, value_714)
                                                    _stmt_stack[-1].append(value_715)
                                                    local_t2p_l2205_6b8e7f2aa9_715 = value_715
                                                    _roots.scopes[-1].append(local_t2p_l2205_6b8e7f2aa9_715)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_717 = local_t2p_l2205_6b8e7f2aa9_715
                                                value_718 = _Cell(value_717)
                                                _stmt_stack[-1].append(value_718)
                                                value_719 = local_t2p_l2203_03124d8564_702
                                                value_720 = _Cell(value_719)
                                                _stmt_stack[-1].append(value_720)
                                                value_721 = local_t2p_l2204_b1cee2ea92_709
                                                value_722 = _Cell(value_721)
                                                _stmt_stack[-1].append(value_722)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_723 = local_t2p_l2139_af7692fc3a_1.get()
                                                        _stmt_stack[-1].append(value_723)
                                                        value_724 = _Cell(value_723)
                                                        _stmt_stack[-1].append(value_724)
                                                        value_725 = _Cell("inject")
                                                        _stmt_stack[-1].append(value_725)
                                                        value_726 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_724, value_725)
                                                        _stmt_stack[-1].append(value_726)
                                                        value_727 = _Cell(value_726)
                                                        _stmt_stack[-1].append(value_727)
                                                        value_728 = _roots.keep(_Vector([value_727], 1))
                                                        local_t2p_l2206_50b2a06aa9_728 = _roots.bind(_Cell(value_728))
                                                    value_730 = _roots.keep(local_t2p_l2206_50b2a06aa9_728)
                                                    value_731 = value_730
                                                value_732 = _Cell(value_731)
                                                _stmt_stack[-1].append(value_732)
                                                value_733 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_718, value_720, value_722, value_732)
                                                _stmt_stack[-1].append(value_733)
                                                value_734 = value_733
                                            return value_734
                                        value_735 = _roots.keep(value_699())
                                        value_736 = _Cell(value_735)
                                        _stmt_stack[-1].append(value_736)
                                        value_737 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_736)
                                        _stmt_stack[-1].append(value_737)
                                        local_t2p_l2207_7e6b794f58_737 = _roots.bind(_Cell(value_737))
                                    _stmt_stack.append([])
                                    try:
                                        value_739 = local_t2p_l2207_7e6b794f58_737.get()
                                        _stmt_stack[-1].append(value_739)
                                        value_740 = _Cell(value_739)
                                        _stmt_stack[-1].append(value_740)
                                        value_741 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_741)
                                        value_742 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_740, value_741)
                                        local_t2p_l2208_2e513eded3_742 = value_742
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_744 = None
                                        try:
                                            try:
                                                def value_746():
                                                    nonlocal local_t2p_l2208_2e513eded3_742
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_747 = local_t2p_l2208_2e513eded3_742
                                                                value_748 = value_747 >= 0.0
                                                                value_749 = value_748
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_749:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_750 = local_t2p_l2207_7e6b794f58_737.get()
                                                                    _stmt_stack[-1].append(value_750)
                                                                    value_751 = _Cell(value_750)
                                                                    _stmt_stack[-1].append(value_751)
                                                                    value_752 = local_t2p_l2208_2e513eded3_742
                                                                    value_753 = _Cell(value_752)
                                                                    _stmt_stack[-1].append(value_753)
                                                                    value_754 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_751, value_753)
                                                                    _stmt_stack[-1].append(value_754)
                                                                    value_755 = _Cell(value_754)
                                                                    _stmt_stack[-1].append(value_755)
                                                                    value_756 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_755)
                                                                    local_t2p_l2209_153e489c1a_756 = value_756
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_758 = local_t2p_l2139_af7692fc3a_1.get()
                                                                            local_t2p_l2210_b4a30a906c_758 = value_758
                                                                            _roots.scopes[-1].append(local_t2p_l2210_b4a30a906c_758)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_760 = local_t2p_l2210_b4a30a906c_758
                                                                            value_761 = _Cell(value_760)
                                                                            _stmt_stack[-1].append(value_761)
                                                                            value_762 = "_checkImpl"
                                                                            value_763 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_762,))
                                                                            _stmt_stack[-1].append(value_763)
                                                                            value_764 = _Cell(value_763)
                                                                            _stmt_stack[-1].append(value_764)
                                                                            value_765 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_761, value_764)
                                                                            _stmt_stack[-1].append(value_765)
                                                                            local_t2p_l2211_88f19e068a_765 = value_765
                                                                            _roots.scopes[-1].append(local_t2p_l2211_88f19e068a_765)
                                                                        with _roots.heap.statement_context:
                                                                            value_767 = local_t2p_l2210_b4a30a906c_758
                                                                            value_768 = _Cell(value_767)
                                                                            _stmt_stack[-1].append(value_768)
                                                                            value_769 = local_t2p_l2211_88f19e068a_765
                                                                            value_770 = _Cell(value_769)
                                                                            _stmt_stack[-1].append(value_770)
                                                                            value_771 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_768, value_770)
                                                                            _stmt_stack[-1].append(value_771)
                                                                            local_t2p_l2212_cbd54913f3_771 = value_771
                                                                            _roots.scopes[-1].append(local_t2p_l2212_cbd54913f3_771)
                                                                        value_773 = local_t2p_l2212_cbd54913f3_771
                                                                        value_774 = _Cell(value_773)
                                                                        _stmt_stack[-1].append(value_774)
                                                                        value_775 = local_t2p_l2210_b4a30a906c_758
                                                                        value_776 = _Cell(value_775)
                                                                        _stmt_stack[-1].append(value_776)
                                                                        value_777 = local_t2p_l2211_88f19e068a_765
                                                                        value_778 = _Cell(value_777)
                                                                        _stmt_stack[-1].append(value_778)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_779 = local_t2p_l2209_153e489c1a_756
                                                                                value_780 = value_779
                                                                                value_781 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_780,))
                                                                                value_782 = _Cell(value_781)
                                                                                value_783 = _Vector([value_782], 1)
                                                                                local_t2p_l2213_3f617efb4d_783 = _roots.bind(_Cell(value_783))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_785 = _roots.keep(local_t2p_l2213_3f617efb4d_783)
                                                                            value_786 = value_785
                                                                        value_787 = _Cell(value_786)
                                                                        _stmt_stack[-1].append(value_787)
                                                                        value_788 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_774, value_776, value_778, value_787)
                                                                        _stmt_stack[-1].append(value_788)
                                                                        value_789 = value_788
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_790 = local_t2p_l2207_7e6b794f58_737.get()
                                                                    _stmt_stack[-1].append(value_790)
                                                                    value_791 = _Cell(value_790)
                                                                    _stmt_stack[-1].append(value_791)
                                                                    value_792 = local_t2p_l2208_2e513eded3_742
                                                                    value_793 = value_792 + 1.0
                                                                    value_794 = _Cell(value_793)
                                                                    _stmt_stack[-1].append(value_794)
                                                                    value_795 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_791, value_794)
                                                                    local_t2p_l2208_2e513eded3_742 = value_795
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_746()
                                            except _Thrown as value_745:
                                                if value_745.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l2214_f5d40c78d1_795 = _roots.bind(_Cell(value_745.value))
                                                        with _roots.heap.statement_context:
                                                            value_797 = None
                                                            try:
                                                                try:
                                                                    def value_799():
                                                                        nonlocal local_t2p_l2208_2e513eded3_742
                                                                        with _roots.heap.statement_context:
                                                                            value_800 = local_t2p_l2207_7e6b794f58_737.get()
                                                                            _stmt_stack[-1].append(value_800)
                                                                            value_801 = _Cell(value_800)
                                                                            _stmt_stack[-1].append(value_801)
                                                                            value_802 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_801)
                                                                    value_799()
                                                                except _Thrown as value_798:
                                                                    if value_798.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l2215_cc92003ec6_802 = _roots.bind(_Cell(value_798.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_798:
                                                                value_797 = value_798
                                                            if not isinstance(value_797, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_797):
                                                                        pass
                                                                except BaseException as value_798:
                                                                    value_797 = value_798
                                                            if value_797 is not None:
                                                                raise value_797
                                                        with _roots.heap.statement_context:
                                                            value_804 = local_t2p_l2214_f5d40c78d1_795.get()
                                                            _stmt_stack[-1].append(value_804)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_804, True)
                                                else:
                                                    raise
                                        except BaseException as value_745:
                                            value_744 = value_745
                                        if not isinstance(value_744, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_744):
                                                    def value_805():
                                                        nonlocal local_t2p_l2208_2e513eded3_742
                                                        with _roots.heap.statement_context:
                                                            value_806 = local_t2p_l2207_7e6b794f58_737.get()
                                                            _stmt_stack[-1].append(value_806)
                                                            value_807 = _Cell(value_806)
                                                            _stmt_stack[-1].append(value_807)
                                                            value_808 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_807)
                                                    value_805()
                                            except BaseException as value_745:
                                                value_744 = value_745
                                        if value_744 is not None:
                                            raise value_744
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_809 = local_t2p_l2139_af7692fc3a_1.get()
                                        local_t2p_l2216_a79b808d12_809 = value_809
                                        _roots.scopes[-1].append(local_t2p_l2216_a79b808d12_809)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_811 = local_t2p_l2216_a79b808d12_809
                                        value_812 = _Cell(value_811)
                                        _stmt_stack[-1].append(value_812)
                                        value_813 = "_refresh"
                                        value_814 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_813,))
                                        _stmt_stack[-1].append(value_814)
                                        value_815 = _Cell(value_814)
                                        _stmt_stack[-1].append(value_815)
                                        value_816 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_812, value_815)
                                        _stmt_stack[-1].append(value_816)
                                        local_t2p_l2217_917c6f84b1_816 = value_816
                                        _roots.scopes[-1].append(local_t2p_l2217_917c6f84b1_816)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_818 = local_t2p_l2216_a79b808d12_809
                                        value_819 = _Cell(value_818)
                                        _stmt_stack[-1].append(value_819)
                                        value_820 = local_t2p_l2217_917c6f84b1_816
                                        value_821 = _Cell(value_820)
                                        _stmt_stack[-1].append(value_821)
                                        value_822 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_819, value_821)
                                        _stmt_stack[-1].append(value_822)
                                        local_t2p_l2218_286f39190c_822 = value_822
                                        _roots.scopes[-1].append(local_t2p_l2218_286f39190c_822)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_824 = local_t2p_l2218_286f39190c_822
                                    value_825 = _Cell(value_824)
                                    _stmt_stack[-1].append(value_825)
                                    value_826 = local_t2p_l2216_a79b808d12_809
                                    value_827 = _Cell(value_826)
                                    _stmt_stack[-1].append(value_827)
                                    value_828 = local_t2p_l2217_917c6f84b1_816
                                    value_829 = _Cell(value_828)
                                    _stmt_stack[-1].append(value_829)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_830 = _Vector([], 0)
                                            local_t2p_l2219_71a3c29293_830 = _roots.bind(_Cell(value_830))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_832 = _roots.keep(local_t2p_l2219_71a3c29293_830)
                                        value_833 = value_832
                                    value_834 = _Cell(value_833)
                                    _stmt_stack[-1].append(value_834)
                                    value_835 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_825, value_827, value_829, value_834)
                                    _stmt_stack[-1].append(value_835)
                                    value_836 = value_835
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_837 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2220_a1cb645d3d_837 = value_837
                                _roots.scopes[-1].append(local_t2p_l2220_a1cb645d3d_837)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_839 = "id"
                                value_840 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_839,))
                                local_t2p_l2221_8df52da5c4_840 = value_840
                                _roots.scopes[-1].append(local_t2p_l2221_8df52da5c4_840)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_842 = 0.0
                                    value_843 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_842,))
                                    local_t2p_l2222_483c1c1ad0_843 = value_843
                                    _roots.scopes[-1].append(local_t2p_l2222_483c1c1ad0_843)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_845 = local_t2p_l2220_a1cb645d3d_837
                                    value_846 = _Cell(value_845)
                                    _stmt_stack[-1].append(value_846)
                                    value_847 = local_t2p_l2221_8df52da5c4_840
                                    value_848 = _Cell(value_847)
                                    _stmt_stack[-1].append(value_848)
                                    value_849 = local_t2p_l2222_483c1c1ad0_843
                                    value_850 = _Cell(value_849)
                                    _stmt_stack[-1].append(value_850)
                                    value_851 = _Cell(True)
                                    _stmt_stack[-1].append(value_851)
                                    value_852 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_846, value_848, value_850, value_851)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_853 = local_t2p_l2222_483c1c1ad0_843
                                value_854 = value_853
                            value_855 = _roots.keep(value_854)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_856 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2223_9cfcc964e7_856 = value_856
                                _roots.scopes[-1].append(local_t2p_l2223_9cfcc964e7_856)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_858 = "ctx"
                                value_859 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_858,))
                                local_t2p_l2224_9f4ab76236_859 = value_859
                                _roots.scopes[-1].append(local_t2p_l2224_9f4ab76236_859)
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
                                            value_861 = local_t2p_l2139_af7692fc3a_1.get()
                                            local_t2p_l2225_53e40170c7_861 = _roots.bind(_Cell(value_861))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_863 = "context"
                                            value_864 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_863,))
                                            local_t2p_l2226_f180f521b0_864 = _roots.bind(_Cell(value_864))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_866():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_867 = local_t2p_l2140_a332380b36_2.get()
                                                    local_t2p_l2227_2bd3d90331_867 = value_867
                                                    _roots.scopes[-1].append(local_t2p_l2227_2bd3d90331_867)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_869 = local_t2p_l2225_53e40170c7_861.get()
                                                    _stmt_stack[-1].append(value_869)
                                                    value_870 = _Cell(value_869)
                                                    _stmt_stack[-1].append(value_870)
                                                    value_871 = local_t2p_l2226_f180f521b0_864.get()
                                                    _stmt_stack[-1].append(value_871)
                                                    value_872 = _Cell(value_871)
                                                    _stmt_stack[-1].append(value_872)
                                                    value_873 = local_t2p_l2227_2bd3d90331_867
                                                    value_874 = _Cell(value_873)
                                                    _stmt_stack[-1].append(value_874)
                                                    value_875 = _Cell(True)
                                                    _stmt_stack[-1].append(value_875)
                                                    value_876 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_870, value_872, value_874, value_875)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_877 = local_t2p_l2227_2bd3d90331_867
                                                value_878 = value_877
                                            return value_878
                                        value_879 = _roots.keep(value_866())
                                        value_880 = value_879
                                    local_t2p_l2228_f8682416b5_880 = value_880
                                    _roots.scopes[-1].append(local_t2p_l2228_f8682416b5_880)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_882 = local_t2p_l2223_9cfcc964e7_856
                                    value_883 = _Cell(value_882)
                                    _stmt_stack[-1].append(value_883)
                                    value_884 = local_t2p_l2224_9f4ab76236_859
                                    value_885 = _Cell(value_884)
                                    _stmt_stack[-1].append(value_885)
                                    value_886 = local_t2p_l2228_f8682416b5_880
                                    value_887 = _Cell(value_886)
                                    _stmt_stack[-1].append(value_887)
                                    value_888 = _Cell(True)
                                    _stmt_stack[-1].append(value_888)
                                    value_889 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_883, value_885, value_887, value_888)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_890 = local_t2p_l2228_f8682416b5_880
                                value_891 = value_890
                            value_892 = _roots.keep(value_891)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_893 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2229_0b4e5c2943_893 = value_893
                                _roots.scopes[-1].append(local_t2p_l2229_0b4e5c2943_893)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_895 = "state"
                                value_896 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_895,))
                                local_t2p_l2230_93866a0b9b_896 = value_896
                                _roots.scopes[-1].append(local_t2p_l2230_93866a0b9b_896)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_898 = 2.0
                                    value_899 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_898,))
                                    local_t2p_l2231_9b2a490b24_899 = value_899
                                    _roots.scopes[-1].append(local_t2p_l2231_9b2a490b24_899)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_901 = local_t2p_l2229_0b4e5c2943_893
                                    value_902 = _Cell(value_901)
                                    _stmt_stack[-1].append(value_902)
                                    value_903 = local_t2p_l2230_93866a0b9b_896
                                    value_904 = _Cell(value_903)
                                    _stmt_stack[-1].append(value_904)
                                    value_905 = local_t2p_l2231_9b2a490b24_899
                                    value_906 = _Cell(value_905)
                                    _stmt_stack[-1].append(value_906)
                                    value_907 = _Cell(True)
                                    _stmt_stack[-1].append(value_907)
                                    value_908 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_902, value_904, value_906, value_907)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_909 = local_t2p_l2231_9b2a490b24_899
                                value_910 = value_909
                            value_911 = _roots.keep(value_910)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_912 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2232_404e9e3f0f_912 = value_912
                                _roots.scopes[-1].append(local_t2p_l2232_404e9e3f0f_912)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_914 = "committed"
                                value_915 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_914,))
                                local_t2p_l2233_2bdeed0a57_915 = value_915
                                _roots.scopes[-1].append(local_t2p_l2233_2bdeed0a57_915)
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
                                            value_917 = _Cell("Object")
                                            _stmt_stack[-1].append(value_917)
                                            value_918 = _Cell(True)
                                            _stmt_stack[-1].append(value_918)
                                            value_919 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_917, value_918)
                                            _stmt_stack[-1].append(value_919)
                                            local_t2p_l2234_5f94661316_919 = value_919
                                            _roots.scopes[-1].append(local_t2p_l2234_5f94661316_919)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_921 = local_t2p_l2234_5f94661316_919
                                            value_922 = _Cell(value_921)
                                            _stmt_stack[-1].append(value_922)
                                            value_923 = "create"
                                            value_924 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_923,))
                                            _stmt_stack[-1].append(value_924)
                                            value_925 = _Cell(value_924)
                                            _stmt_stack[-1].append(value_925)
                                            value_926 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_922, value_925)
                                            _stmt_stack[-1].append(value_926)
                                            local_t2p_l2235_c0d4f60c97_926 = value_926
                                            _roots.scopes[-1].append(local_t2p_l2235_c0d4f60c97_926)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_928 = local_t2p_l2234_5f94661316_919
                                            value_929 = _Cell(value_928)
                                            _stmt_stack[-1].append(value_929)
                                            value_930 = local_t2p_l2235_c0d4f60c97_926
                                            value_931 = _Cell(value_930)
                                            _stmt_stack[-1].append(value_931)
                                            value_932 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_929, value_931)
                                            _stmt_stack[-1].append(value_932)
                                            local_t2p_l2236_4678a28fb0_932 = value_932
                                            _roots.scopes[-1].append(local_t2p_l2236_4678a28fb0_932)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_934 = local_t2p_l2236_4678a28fb0_932
                                        value_935 = _Cell(value_934)
                                        _stmt_stack[-1].append(value_935)
                                        value_936 = local_t2p_l2234_5f94661316_919
                                        value_937 = _Cell(value_936)
                                        _stmt_stack[-1].append(value_937)
                                        value_938 = local_t2p_l2235_c0d4f60c97_926
                                        value_939 = _Cell(value_938)
                                        _stmt_stack[-1].append(value_939)
                                        def value_940():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_941 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    value_942 = _Cell(value_941)
                                                    value_943 = _Vector([value_942], 1)
                                                    local_t2p_l2237_6750f387a5_943 = _roots.bind(_Cell(value_943))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_945 = _roots.keep(local_t2p_l2237_6750f387a5_943)
                                                value_946 = value_945
                                            return value_946
                                        value_947 = _roots.keep(value_940())
                                        value_948 = _Cell(value_947)
                                        _stmt_stack[-1].append(value_948)
                                        value_949 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_935, value_937, value_939, value_948)
                                        _stmt_stack[-1].append(value_949)
                                        value_950 = value_949
                                    local_t2p_l2238_9b79c57cb6_950 = value_950
                                    _roots.scopes[-1].append(local_t2p_l2238_9b79c57cb6_950)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_952 = local_t2p_l2232_404e9e3f0f_912
                                    value_953 = _Cell(value_952)
                                    _stmt_stack[-1].append(value_953)
                                    value_954 = local_t2p_l2233_2bdeed0a57_915
                                    value_955 = _Cell(value_954)
                                    _stmt_stack[-1].append(value_955)
                                    value_956 = local_t2p_l2238_9b79c57cb6_950
                                    value_957 = _Cell(value_956)
                                    _stmt_stack[-1].append(value_957)
                                    value_958 = _Cell(True)
                                    _stmt_stack[-1].append(value_958)
                                    value_959 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_953, value_955, value_957, value_958)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_960 = local_t2p_l2238_9b79c57cb6_950
                                value_961 = value_960
                            value_962 = _roots.keep(value_961)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_963 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2239_37526dad64_963 = value_963
                                _roots.scopes[-1].append(local_t2p_l2239_37526dad64_963)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_965 = "_runner"
                                value_966 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_965,))
                                local_t2p_l2240_ef94eb23d6_966 = value_966
                                _roots.scopes[-1].append(local_t2p_l2240_ef94eb23d6_966)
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
                                            value_968 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_968)
                                            local_t2p_l2241_fc2f39dc5b_968 = value_968
                                            _roots.scopes[-1].append(local_t2p_l2241_fc2f39dc5b_968)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_970 = local_t2p_l2241_fc2f39dc5b_968
                                            value_971 = _Cell(value_970)
                                            _stmt_stack[-1].append(value_971)
                                            value_972 = _Cell("epoch")
                                            _stmt_stack[-1].append(value_972)
                                            value_973 = "0"
                                            value_974 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_973,))
                                            _stmt_stack[-1].append(value_974)
                                            value_975 = _Cell(value_974)
                                            _stmt_stack[-1].append(value_975)
                                            value_976 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_971, value_972, value_975)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_977 = local_t2p_l2241_fc2f39dc5b_968
                                            value_978 = _Cell(value_977)
                                            _stmt_stack[-1].append(value_978)
                                            value_979 = _Cell("getOuterStack")
                                            _stmt_stack[-1].append(value_979)
                                            value_980 = local_t2p_l2144_a848b50348_6.get()
                                            _stmt_stack[-1].append(value_980)
                                            value_981 = _Cell(value_980)
                                            _stmt_stack[-1].append(value_981)
                                            value_982 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_978, value_979, value_981)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_983 = local_t2p_l2241_fc2f39dc5b_968
                                            value_984 = _Cell(value_983)
                                            _stmt_stack[-1].append(value_984)
                                            value_985 = _Cell("execute")
                                            _stmt_stack[-1].append(value_985)
                                            value_986 = _Cell("execute")
                                            _stmt_stack[-1].append(value_986)
                                            value_987 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_987)
                                            value_988 = _Cell("")
                                            _stmt_stack[-1].append(value_988)
                                            value_989 = _Cell(False)
                                            _stmt_stack[-1].append(value_989)
                                            value_990 = _Cell(True)
                                            _stmt_stack[-1].append(value_990)
                                            value_991 = local_t2p_l2138_70ba8f31e4_0.get()
                                            _stmt_stack[-1].append(value_991)
                                            value_992 = _Cell(value_991)
                                            _stmt_stack[-1].append(value_992)
                                            def value_993(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_994 = capture0.get()
                                                    value_995 = _Cell(value_994)
                                                    return value_993(value_995)
                                                return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_1228_a19f8c31d4), (state, capture0,))
                                            value_996 = _roots.keep(value_993(value_992))
                                            value_997 = _Cell(value_996)
                                            _stmt_stack[-1].append(value_997)
                                            value_998 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_986, value_987, value_988, value_989, value_990, value_997)
                                            _stmt_stack[-1].append(value_998)
                                            value_999 = _Cell(value_998)
                                            _stmt_stack[-1].append(value_999)
                                            value_1000 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_984, value_985, value_999)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_1001 = local_t2p_l2241_fc2f39dc5b_968
                                            value_1002 = _Cell(value_1001)
                                            _stmt_stack[-1].append(value_1002)
                                            value_1003 = _Cell("collect")
                                            _stmt_stack[-1].append(value_1003)
                                            value_1004 = local_t2p_l2156_3417de69d5_235
                                            value_1005 = _Cell(value_1004)
                                            _stmt_stack[-1].append(value_1005)
                                            value_1006 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1005)
                                            _stmt_stack[-1].append(value_1006)
                                            value_1007 = _Cell(value_1006)
                                            _stmt_stack[-1].append(value_1007)
                                            value_1008 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1002, value_1003, value_1007)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1009 = local_t2p_l2241_fc2f39dc5b_968
                                        value_1010 = value_1009
                                    local_t2p_l2242_5801068fa5_1010 = value_1010
                                    _roots.scopes[-1].append(local_t2p_l2242_5801068fa5_1010)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1012 = local_t2p_l2239_37526dad64_963
                                    value_1013 = _Cell(value_1012)
                                    _stmt_stack[-1].append(value_1013)
                                    value_1014 = local_t2p_l2240_ef94eb23d6_966
                                    value_1015 = _Cell(value_1014)
                                    _stmt_stack[-1].append(value_1015)
                                    value_1016 = local_t2p_l2242_5801068fa5_1010
                                    value_1017 = _Cell(value_1016)
                                    _stmt_stack[-1].append(value_1017)
                                    value_1018 = _Cell(True)
                                    _stmt_stack[-1].append(value_1018)
                                    value_1019 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1013, value_1015, value_1017, value_1018)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1020 = local_t2p_l2242_5801068fa5_1010
                                value_1021 = value_1020
                            value_1022 = _roots.keep(value_1021)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_1023 = local_t2p_l2139_af7692fc3a_1.get()
                                local_t2p_l2243_4c84cda429_1023 = value_1023
                                _roots.scopes[-1].append(local_t2p_l2243_4c84cda429_1023)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_1025 = "dispose"
                                value_1026 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1025,))
                                local_t2p_l2244_fba5a58686_1026 = value_1026
                                _roots.scopes[-1].append(local_t2p_l2244_fba5a58686_1026)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1028 = _Cell("")
                                    _stmt_stack[-1].append(value_1028)
                                    value_1029 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1029)
                                    value_1030 = _Cell("")
                                    _stmt_stack[-1].append(value_1030)
                                    value_1031 = _Cell(False)
                                    _stmt_stack[-1].append(value_1031)
                                    value_1032 = _Cell(True)
                                    _stmt_stack[-1].append(value_1032)
                                    value_1033 = local_t2p_l2138_70ba8f31e4_0.get()
                                    _stmt_stack[-1].append(value_1033)
                                    value_1034 = _Cell(value_1033)
                                    _stmt_stack[-1].append(value_1034)
                                    value_1035 = local_t2p_l2139_af7692fc3a_1.get()
                                    _stmt_stack[-1].append(value_1035)
                                    value_1036 = _Cell(value_1035)
                                    _stmt_stack[-1].append(value_1036)
                                    def value_1037(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1234_a83f492f66(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1038 = capture0.get()
                                            value_1039 = _Cell(value_1038)
                                            value_1040 = capture1.get()
                                            value_1041 = _storage._copy_e18b50ad06c684(value_1040, True)
                                            value_1042 = _Cell(value_1041)
                                            return value_1037(value_1039, value_1042)
                                        return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1234_a83f492f66, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_1234_a83f492f66), (state, capture0, capture1,))
                                    value_1043 = _roots.keep(value_1037(value_1034, value_1036))
                                    value_1044 = _Cell(value_1043)
                                    _stmt_stack[-1].append(value_1044)
                                    value_1045 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1028, value_1029, value_1030, value_1031, value_1032, value_1044)
                                    _stmt_stack[-1].append(value_1045)
                                    local_t2p_l2245_ae922251fc_1045 = value_1045
                                    _roots.scopes[-1].append(local_t2p_l2245_ae922251fc_1045)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1047 = local_t2p_l2243_4c84cda429_1023
                                    value_1048 = _Cell(value_1047)
                                    _stmt_stack[-1].append(value_1048)
                                    value_1049 = local_t2p_l2244_fba5a58686_1026
                                    value_1050 = _Cell(value_1049)
                                    _stmt_stack[-1].append(value_1050)
                                    value_1051 = local_t2p_l2245_ae922251fc_1045
                                    value_1052 = _Cell(value_1051)
                                    _stmt_stack[-1].append(value_1052)
                                    value_1053 = _Cell(True)
                                    _stmt_stack[-1].append(value_1053)
                                    value_1054 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1048, value_1050, value_1052, value_1053)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1055 = local_t2p_l2245_ae922251fc_1045
                                value_1056 = value_1055
                            value_1057 = _roots.keep(value_1056)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1058 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1058)
                raise _Return(value_1058)
            except (_Return, _Thrown) as _stmt_error:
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
