# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3 = False
def fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3"
    global _linked_fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3, unit_8e3a9c397fa9, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee(state)
                local_t2p_l7_cf2c831fd4_1 = value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_3 = unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_top_35917____7a3084a9ce(state)
                local_t2p_l8_73d7c64049_3 = value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a = False
def fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a(state, local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l320_011cf9de93_2, local_t2p_l321_fbd27d887b_3, local_t2p_l322_de35ee4485_4, local_t2p_l323_ed570822ba_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a = True
    with state._heap.frame(state, (local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l320_011cf9de93_2, local_t2p_l321_fbd27d887b_3, local_t2p_l322_de35ee4485_4, local_t2p_l323_ed570822ba_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("state")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l324_b4cf9a5979_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("horizontal")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l325_70cef00322_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("useTransform")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l326_c078a6d1d4_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("posAxis")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l327_e6eb69a503_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("scrollMargin")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l328_670452ffce_25 = _roots.bind(_Cell(value_25))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = _Cell("items")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l329_66e44cccec_29 = value_29
                _roots.scopes[-1].append(local_t2p_l329_66e44cccec_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l324_b4cf9a5979_9.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l318_9016ab678c_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("current")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = local_t2p_l324_b4cf9a5979_9.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("enabled")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                        value_49 = not (value_48)
                        value_50 = value_49
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l330_a7a556d2e6_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l330_a7a556d2e6_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = local_t2p_l330_a7a556d2e6_51
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_54)
                    if value_55:
                        value_57 = local_t2p_l330_a7a556d2e6_51
                        value_56 = value_57
                    else:
                        value_58 = local_t2p_l324_b4cf9a5979_9.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("container")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                        value_66 = not (value_65)
                        value_67 = value_66
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
                        _stmt_stack[-1].append(value_68)
                        value_56 = value_68
                    value_69 = _roots.keep(value_56)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_72)
                        raise _Return(value_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l319_55f9447d0a_1.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    try:
                        value_79 = local_t2p_l323_ed570822ba_5.get()
                        value_80 = _Cell(value_79)
                        value_81 = _Vector([value_80], 1)
                        local_t2p_l331_04a0b96ad3_81 = _roots.bind(_Cell(value_81))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = _roots.keep(local_t2p_l331_04a0b96ad3_81)
                    value_84 = value_83
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("applyContainerSize")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_76, value_78, value_85, value_86, value_87)
                _stmt_stack[-1].append(value_88)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l325_70cef00322_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l323_ed570822ba_5.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("options")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("horizontal")
                _stmt_stack[-1].append(value_96)
                value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_98)
                value_100 = not (value_99)
                value_101 = value_100
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_103)
                value_105 = not (value_104)
                value_106 = value_105
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_90, value_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l326_c078a6d1d4_17.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l324_b4cf9a5979_9.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("mode")
                _stmt_stack[-1].append(value_116)
                value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = "transform"
                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_118, value_121)
                value_123 = value_122
                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_111, value_125)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_127 = local_t2p_l327_e6eb69a503_21.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l325_70cef00322_13.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                if value_133:
                    value_135 = "left"
                    value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                    _stmt_stack[-1].append(value_136)
                    value_134 = value_136
                else:
                    value_137 = "top"
                    value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                    _stmt_stack[-1].append(value_138)
                    value_134 = value_138
                value_139 = _Cell(value_134)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_128, value_139)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_141 = local_t2p_l328_670452ffce_25.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = local_t2p_l323_ed570822ba_5.get()
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("options")
                _stmt_stack[-1].append(value_145)
                value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("scrollMargin")
                _stmt_stack[-1].append(value_148)
                value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_142, value_150)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_152 = local_t2p_l329_66e44cccec_29
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                with _roots.heap.scope_context:
                    try:
                        value_154 = local_t2p_l323_ed570822ba_5.get()
                        local_t2p_l332_2e8e5cea2c_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_154)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l332_2e8e5cea2c_154
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = "getVirtualItems"
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_157, value_160)
                        _stmt_stack[-1].append(value_161)
                        local_t2p_l333_c4a0bbdee7_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l333_c4a0bbdee7_161)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_163 = local_t2p_l332_2e8e5cea2c_154
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l333_c4a0bbdee7_161
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_164, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l334_b526001ead_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l334_b526001ead_167)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_169 = local_t2p_l334_b526001ead_167
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = local_t2p_l332_2e8e5cea2c_154
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = local_t2p_l333_c4a0bbdee7_161
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    with _roots.heap.scope_context:
                        try:
                            value_175 = _Vector([], 0)
                            local_t2p_l335_a902c26e78_175 = _roots.bind(_Cell(value_175))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_177 = _roots.keep(local_t2p_l335_a902c26e78_175)
                        value_178 = value_177
                    value_179 = _Cell(value_178)
                    _stmt_stack[-1].append(value_179)
                    value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_170, value_172, value_174, value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = value_180
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_153, value_182)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_184 = local_t2p_l329_66e44cccec_29
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_187)
                        _stmt_stack[-1].append(value_188)
                        local_t2p_l336_38fbb941ca_188 = _roots.bind(_Cell(value_188))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_190 = local_t2p_l336_38fbb941ca_188.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(0.0)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_191, value_192)
                        local_t2p_l337_e2a8cb9c5b_193 = value_193
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_195 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_197 = local_t2p_l337_e2a8cb9c5b_193
                                            value_198 = value_197 >= 0.0
                                            value_199 = value_198
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_199:
                                            break
                                        try:
                                            def value_200():
                                                nonlocal local_t2p_l337_e2a8cb9c5b_193
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_201 = local_t2p_l336_38fbb941ca_188.get()
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = _Cell(value_201)
                                                        _stmt_stack[-1].append(value_202)
                                                        value_203 = local_t2p_l337_e2a8cb9c5b_193
                                                        value_204 = _Cell(value_203)
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_202, value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        local_t2p_l338_73e917c1d2_205 = value_205
                                                        _roots.scopes[-1].append(local_t2p_l338_73e917c1d2_205)
                                                    with _roots.heap.statement_context:
                                                        value_207 = _Cell("next")
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = _Cell(False)
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_207, value_208)
                                                        _stmt_stack[-1].append(value_209)
                                                        local_t2p_l339_697156627f_209 = value_209
                                                        _roots.scopes[-1].append(local_t2p_l339_697156627f_209)
                                                    with _roots.heap.statement_context:
                                                        value_211 = _Cell("el")
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = _Cell(False)
                                                        _stmt_stack[-1].append(value_212)
                                                        value_213 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_211, value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        local_t2p_l340_8671252379_213 = value_213
                                                        _roots.scopes[-1].append(local_t2p_l340_8671252379_213)
                                                    with _roots.heap.statement_context:
                                                        value_215 = local_t2p_l339_697156627f_209
                                                        value_216 = _Cell(value_215)
                                                        _stmt_stack[-1].append(value_216)
                                                        value_217 = local_t2p_l338_73e917c1d2_205
                                                        value_218 = _Cell(value_217)
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = _Cell("start")
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_218, value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = _Cell(value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = local_t2p_l328_670452ffce_25.get()
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell(value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = _Cell(value_224)
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_221, value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = _Cell(value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_216, value_227)
                                                    with _roots.heap.statement_context:
                                                        value_229 = local_t2p_l340_8671252379_213
                                                        value_230 = _Cell(value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_231 = local_t2p_l323_ed570822ba_5.get()
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = _Cell(value_231)
                                                                _stmt_stack[-1].append(value_232)
                                                                value_233 = _Cell("elementsCache")
                                                                _stmt_stack[-1].append(value_233)
                                                                value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                                                                _stmt_stack[-1].append(value_234)
                                                                local_t2p_l341_e05c5baa67_234 = value_234
                                                                _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_234)
                                                            with _roots.heap.statement_context:
                                                                value_236 = local_t2p_l341_e05c5baa67_234
                                                                value_237 = _Cell(value_236)
                                                                _stmt_stack[-1].append(value_237)
                                                                value_238 = "get"
                                                                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = _Cell(value_239)
                                                                _stmt_stack[-1].append(value_240)
                                                                value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_237, value_240)
                                                                _stmt_stack[-1].append(value_241)
                                                                local_t2p_l342_b343c6b969_241 = value_241
                                                                _roots.scopes[-1].append(local_t2p_l342_b343c6b969_241)
                                                            with _roots.heap.statement_context:
                                                                value_243 = local_t2p_l341_e05c5baa67_234
                                                                value_244 = _Cell(value_243)
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = local_t2p_l342_b343c6b969_241
                                                                value_246 = _Cell(value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_244, value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                local_t2p_l343_a5205c3b57_247 = value_247
                                                                _roots.scopes[-1].append(local_t2p_l343_a5205c3b57_247)
                                                            value_249 = local_t2p_l343_a5205c3b57_247
                                                            value_250 = _Cell(value_249)
                                                            _stmt_stack[-1].append(value_250)
                                                            value_251 = local_t2p_l341_e05c5baa67_234
                                                            value_252 = _Cell(value_251)
                                                            _stmt_stack[-1].append(value_252)
                                                            value_253 = local_t2p_l342_b343c6b969_241
                                                            value_254 = _Cell(value_253)
                                                            _stmt_stack[-1].append(value_254)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_255 = local_t2p_l338_73e917c1d2_205
                                                                    value_256 = _Cell(value_255)
                                                                    _stmt_stack[-1].append(value_256)
                                                                    value_257 = _Cell("key")
                                                                    _stmt_stack[-1].append(value_257)
                                                                    value_258 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_256, value_257)
                                                                    _stmt_stack[-1].append(value_258)
                                                                    value_259 = _Cell(value_258)
                                                                    _stmt_stack[-1].append(value_259)
                                                                    value_260 = _roots.keep(_Vector([value_259], 1))
                                                                    local_t2p_l344_14dfc5db96_260 = _roots.bind(_Cell(value_260))
                                                                value_262 = _roots.keep(local_t2p_l344_14dfc5db96_260)
                                                                value_263 = value_262
                                                            value_264 = _Cell(value_263)
                                                            _stmt_stack[-1].append(value_264)
                                                            value_265 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_250, value_252, value_254, value_264)
                                                            _stmt_stack[-1].append(value_265)
                                                            value_266 = value_265
                                                        value_267 = _Cell(value_266)
                                                        _stmt_stack[-1].append(value_267)
                                                        value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_230, value_267)
                                                    with _roots.heap.statement_context:
                                                        value_269 = local_t2p_l340_8671252379_213
                                                        value_270 = _Cell(value_269)
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270)
                                                        _stmt_stack[-1].append(value_271)
                                                        value_272 = _Cell(value_271)
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_272)
                                                        value_274 = not (value_273)
                                                        value_275 = value_274
                                                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_275,))
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = _Cell(value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        value_278 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_277)
                                                        if value_278:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_279 = local_t2p_l324_b4cf9a5979_9.get()
                                                                _stmt_stack[-1].append(value_279)
                                                                value_280 = _Cell(value_279)
                                                                _stmt_stack[-1].append(value_280)
                                                                value_281 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_280)
                                                                _stmt_stack[-1].append(value_281)
                                                                value_282 = _Cell(value_281)
                                                                _stmt_stack[-1].append(value_282)
                                                                value_283 = _Cell("lastPositions")
                                                                _stmt_stack[-1].append(value_283)
                                                                value_284 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_282, value_283)
                                                                _stmt_stack[-1].append(value_284)
                                                                local_t2p_l345_3f7dd99a61_284 = value_284
                                                                _roots.scopes[-1].append(local_t2p_l345_3f7dd99a61_284)
                                                            with _roots.heap.statement_context:
                                                                value_286 = local_t2p_l345_3f7dd99a61_284
                                                                value_287 = _Cell(value_286)
                                                                _stmt_stack[-1].append(value_287)
                                                                value_288 = "get"
                                                                value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                                                _stmt_stack[-1].append(value_289)
                                                                value_290 = _Cell(value_289)
                                                                _stmt_stack[-1].append(value_290)
                                                                value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_287, value_290)
                                                                _stmt_stack[-1].append(value_291)
                                                                local_t2p_l346_6915abd1f2_291 = value_291
                                                                _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_291)
                                                            with _roots.heap.statement_context:
                                                                value_293 = local_t2p_l345_3f7dd99a61_284
                                                                value_294 = _Cell(value_293)
                                                                _stmt_stack[-1].append(value_294)
                                                                value_295 = local_t2p_l346_6915abd1f2_291
                                                                value_296 = _Cell(value_295)
                                                                _stmt_stack[-1].append(value_296)
                                                                value_297 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_294, value_296)
                                                                _stmt_stack[-1].append(value_297)
                                                                local_t2p_l347_8684e3be51_297 = value_297
                                                                _roots.scopes[-1].append(local_t2p_l347_8684e3be51_297)
                                                            value_299 = local_t2p_l347_8684e3be51_297
                                                            value_300 = _Cell(value_299)
                                                            _stmt_stack[-1].append(value_300)
                                                            value_301 = local_t2p_l345_3f7dd99a61_284
                                                            value_302 = _Cell(value_301)
                                                            _stmt_stack[-1].append(value_302)
                                                            value_303 = local_t2p_l346_6915abd1f2_291
                                                            value_304 = _Cell(value_303)
                                                            _stmt_stack[-1].append(value_304)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_305 = local_t2p_l340_8671252379_213
                                                                    value_306 = _Cell(value_305)
                                                                    _stmt_stack[-1].append(value_306)
                                                                    value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306)
                                                                    _stmt_stack[-1].append(value_307)
                                                                    value_308 = _Cell(value_307)
                                                                    _stmt_stack[-1].append(value_308)
                                                                    value_309 = _roots.keep(_Vector([value_308], 1))
                                                                    local_t2p_l348_5ae7dcd2e8_309 = _roots.bind(_Cell(value_309))
                                                                value_311 = _roots.keep(local_t2p_l348_5ae7dcd2e8_309)
                                                                value_312 = value_311
                                                            value_313 = _Cell(value_312)
                                                            _stmt_stack[-1].append(value_313)
                                                            value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_300, value_302, value_304, value_313)
                                                            _stmt_stack[-1].append(value_314)
                                                            value_315 = value_314
                                                        value_316 = _Cell(value_315)
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = local_t2p_l339_697156627f_209
                                                        value_318 = _Cell(value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318)
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = _Cell(value_319)
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_316, value_320)
                                                        value_322 = value_321
                                                        value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_322,))
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = _Cell(value_323)
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_324)
                                                        if value_325:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_326 = local_t2p_l324_b4cf9a5979_9.get()
                                                                _stmt_stack[-1].append(value_326)
                                                                value_327 = _Cell(value_326)
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_327)
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = _Cell(value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = _Cell("lastPositions")
                                                                _stmt_stack[-1].append(value_330)
                                                                value_331 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_329, value_330)
                                                                _stmt_stack[-1].append(value_331)
                                                                local_t2p_l349_5e2d6d5316_331 = value_331
                                                                _roots.scopes[-1].append(local_t2p_l349_5e2d6d5316_331)
                                                            with _roots.heap.statement_context:
                                                                value_333 = local_t2p_l349_5e2d6d5316_331
                                                                value_334 = _Cell(value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = "set"
                                                                value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = _Cell(value_336)
                                                                _stmt_stack[-1].append(value_337)
                                                                value_338 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_334, value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                local_t2p_l350_8dda48208b_338 = value_338
                                                                _roots.scopes[-1].append(local_t2p_l350_8dda48208b_338)
                                                            with _roots.heap.statement_context:
                                                                value_340 = local_t2p_l349_5e2d6d5316_331
                                                                value_341 = _Cell(value_340)
                                                                _stmt_stack[-1].append(value_341)
                                                                value_342 = local_t2p_l350_8dda48208b_338
                                                                value_343 = _Cell(value_342)
                                                                _stmt_stack[-1].append(value_343)
                                                                value_344 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_341, value_343)
                                                                _stmt_stack[-1].append(value_344)
                                                                local_t2p_l351_b2d5fd1391_344 = value_344
                                                                _roots.scopes[-1].append(local_t2p_l351_b2d5fd1391_344)
                                                            value_346 = local_t2p_l351_b2d5fd1391_344
                                                            value_347 = _Cell(value_346)
                                                            _stmt_stack[-1].append(value_347)
                                                            value_348 = local_t2p_l349_5e2d6d5316_331
                                                            value_349 = _Cell(value_348)
                                                            _stmt_stack[-1].append(value_349)
                                                            value_350 = local_t2p_l350_8dda48208b_338
                                                            value_351 = _Cell(value_350)
                                                            _stmt_stack[-1].append(value_351)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_352 = local_t2p_l340_8671252379_213
                                                                    value_353 = _Cell(value_352)
                                                                    _stmt_stack[-1].append(value_353)
                                                                    value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_353)
                                                                    _stmt_stack[-1].append(value_354)
                                                                    value_355 = _Cell(value_354)
                                                                    _stmt_stack[-1].append(value_355)
                                                                    value_356 = local_t2p_l339_697156627f_209
                                                                    value_357 = _Cell(value_356)
                                                                    _stmt_stack[-1].append(value_357)
                                                                    value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357)
                                                                    _stmt_stack[-1].append(value_358)
                                                                    value_359 = _Cell(value_358)
                                                                    _stmt_stack[-1].append(value_359)
                                                                    value_360 = _roots.keep(_Vector([value_355, value_359], 2))
                                                                    local_t2p_l352_a99d0414e6_360 = _roots.bind(_Cell(value_360))
                                                                value_362 = _roots.keep(local_t2p_l352_a99d0414e6_360)
                                                                value_363 = value_362
                                                            value_364 = _Cell(value_363)
                                                            _stmt_stack[-1].append(value_364)
                                                            value_365 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_347, value_349, value_351, value_364)
                                                            _stmt_stack[-1].append(value_365)
                                                            value_366 = value_365
                                                    with _roots.heap.statement_context:
                                                        value_367 = local_t2p_l326_c078a6d1d4_17.get()
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = _Cell(value_367)
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = _Cell(value_369)
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_370)
                                                        if value_371:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_372 = local_t2p_l340_8671252379_213
                                                                        value_373 = _Cell(value_372)
                                                                        _stmt_stack[-1].append(value_373)
                                                                        value_374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_373)
                                                                        _stmt_stack[-1].append(value_374)
                                                                        value_375 = _Cell(value_374)
                                                                        _stmt_stack[-1].append(value_375)
                                                                        value_376 = _Cell("style")
                                                                        _stmt_stack[-1].append(value_376)
                                                                        value_377 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_375, value_376)
                                                                        _stmt_stack[-1].append(value_377)
                                                                        local_t2p_l353_e7ab0aad91_377 = value_377
                                                                        _roots.scopes[-1].append(local_t2p_l353_e7ab0aad91_377)
                                                                    try:
                                                                        value_379 = "transform"
                                                                        value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_379,))
                                                                        local_t2p_l354_3cc7795cc5_380 = value_380
                                                                        _roots.scopes[-1].append(local_t2p_l354_3cc7795cc5_380)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_382 = local_t2p_l325_70cef00322_13.get()
                                                                            _stmt_stack[-1].append(value_382)
                                                                            value_383 = _Cell(value_382)
                                                                            _stmt_stack[-1].append(value_383)
                                                                            value_384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_383)
                                                                            _stmt_stack[-1].append(value_384)
                                                                            value_385 = _Cell(value_384)
                                                                            _stmt_stack[-1].append(value_385)
                                                                            value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_385)
                                                                            if value_386:
                                                                                value_388 = "translate3d("
                                                                                value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_388,))
                                                                                _stmt_stack[-1].append(value_389)
                                                                                value_390 = _Cell(value_389)
                                                                                _stmt_stack[-1].append(value_390)
                                                                                value_391 = local_t2p_l339_697156627f_209
                                                                                value_392 = _Cell(value_391)
                                                                                _stmt_stack[-1].append(value_392)
                                                                                value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392)
                                                                                _stmt_stack[-1].append(value_393)
                                                                                value_394 = _Cell(value_393)
                                                                                _stmt_stack[-1].append(value_394)
                                                                                value_395 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_394)
                                                                                _stmt_stack[-1].append(value_395)
                                                                                value_396 = _Cell(value_395)
                                                                                _stmt_stack[-1].append(value_396)
                                                                                value_397 = "px, 0, 0)"
                                                                                value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_397,))
                                                                                _stmt_stack[-1].append(value_398)
                                                                                value_399 = _Cell(value_398)
                                                                                _stmt_stack[-1].append(value_399)
                                                                                value_400 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_396, value_399)
                                                                                _stmt_stack[-1].append(value_400)
                                                                                value_401 = _Cell(value_400)
                                                                                _stmt_stack[-1].append(value_401)
                                                                                value_402 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_390, value_401)
                                                                                _stmt_stack[-1].append(value_402)
                                                                                value_387 = value_402
                                                                            else:
                                                                                value_403 = "translate3d(0, "
                                                                                value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_403,))
                                                                                _stmt_stack[-1].append(value_404)
                                                                                value_405 = _Cell(value_404)
                                                                                _stmt_stack[-1].append(value_405)
                                                                                value_406 = local_t2p_l339_697156627f_209
                                                                                value_407 = _Cell(value_406)
                                                                                _stmt_stack[-1].append(value_407)
                                                                                value_408 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_407)
                                                                                _stmt_stack[-1].append(value_408)
                                                                                value_409 = _Cell(value_408)
                                                                                _stmt_stack[-1].append(value_409)
                                                                                value_410 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_409)
                                                                                _stmt_stack[-1].append(value_410)
                                                                                value_411 = _Cell(value_410)
                                                                                _stmt_stack[-1].append(value_411)
                                                                                value_412 = "px, 0)"
                                                                                value_413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_412,))
                                                                                _stmt_stack[-1].append(value_413)
                                                                                value_414 = _Cell(value_413)
                                                                                _stmt_stack[-1].append(value_414)
                                                                                value_415 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_411, value_414)
                                                                                _stmt_stack[-1].append(value_415)
                                                                                value_416 = _Cell(value_415)
                                                                                _stmt_stack[-1].append(value_416)
                                                                                value_417 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_405, value_416)
                                                                                _stmt_stack[-1].append(value_417)
                                                                                value_387 = value_417
                                                                            local_t2p_l355_f589554cb5_417 = value_387
                                                                            _roots.scopes[-1].append(local_t2p_l355_f589554cb5_417)
                                                                        with _roots.heap.statement_context:
                                                                            value_419 = local_t2p_l353_e7ab0aad91_377
                                                                            value_420 = _Cell(value_419)
                                                                            _stmt_stack[-1].append(value_420)
                                                                            value_421 = local_t2p_l354_3cc7795cc5_380
                                                                            value_422 = _Cell(value_421)
                                                                            _stmt_stack[-1].append(value_422)
                                                                            value_423 = local_t2p_l355_f589554cb5_417
                                                                            value_424 = _Cell(value_423)
                                                                            _stmt_stack[-1].append(value_424)
                                                                            value_425 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_425)
                                                                            value_426 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_420, value_422, value_424, value_425)
                                                                        value_427 = local_t2p_l355_f589554cb5_417
                                                                        value_428 = value_427
                                                                    value_429 = _roots.keep(value_428)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_430 = local_t2p_l340_8671252379_213
                                                                        value_431 = _Cell(value_430)
                                                                        _stmt_stack[-1].append(value_431)
                                                                        value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_431)
                                                                        _stmt_stack[-1].append(value_432)
                                                                        value_433 = _Cell(value_432)
                                                                        _stmt_stack[-1].append(value_433)
                                                                        value_434 = _Cell("style")
                                                                        _stmt_stack[-1].append(value_434)
                                                                        value_435 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_433, value_434)
                                                                        _stmt_stack[-1].append(value_435)
                                                                        local_t2p_l356_bd67c8ae33_435 = value_435
                                                                        _roots.scopes[-1].append(local_t2p_l356_bd67c8ae33_435)
                                                                    with _roots.heap.statement_context:
                                                                        value_437 = local_t2p_l327_e6eb69a503_21.get()
                                                                        _stmt_stack[-1].append(value_437)
                                                                        value_438 = _Cell(value_437)
                                                                        _stmt_stack[-1].append(value_438)
                                                                        value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438)
                                                                        _stmt_stack[-1].append(value_439)
                                                                        local_t2p_l357_942e417ea2_439 = value_439
                                                                        _roots.scopes[-1].append(local_t2p_l357_942e417ea2_439)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_441 = ""
                                                                            value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                                                                            _stmt_stack[-1].append(value_442)
                                                                            value_443 = _Cell(value_442)
                                                                            _stmt_stack[-1].append(value_443)
                                                                            value_444 = local_t2p_l339_697156627f_209
                                                                            value_445 = _Cell(value_444)
                                                                            _stmt_stack[-1].append(value_445)
                                                                            value_446 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_445)
                                                                            _stmt_stack[-1].append(value_446)
                                                                            value_447 = _Cell(value_446)
                                                                            _stmt_stack[-1].append(value_447)
                                                                            value_448 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_447)
                                                                            _stmt_stack[-1].append(value_448)
                                                                            value_449 = _Cell(value_448)
                                                                            _stmt_stack[-1].append(value_449)
                                                                            value_450 = "px"
                                                                            value_451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_450,))
                                                                            _stmt_stack[-1].append(value_451)
                                                                            value_452 = _Cell(value_451)
                                                                            _stmt_stack[-1].append(value_452)
                                                                            value_453 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_449, value_452)
                                                                            _stmt_stack[-1].append(value_453)
                                                                            value_454 = _Cell(value_453)
                                                                            _stmt_stack[-1].append(value_454)
                                                                            value_455 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_443, value_454)
                                                                            _stmt_stack[-1].append(value_455)
                                                                            local_t2p_l358_0a0b7adb78_455 = value_455
                                                                            _roots.scopes[-1].append(local_t2p_l358_0a0b7adb78_455)
                                                                        with _roots.heap.statement_context:
                                                                            value_457 = local_t2p_l356_bd67c8ae33_435
                                                                            value_458 = _Cell(value_457)
                                                                            _stmt_stack[-1].append(value_458)
                                                                            value_459 = local_t2p_l357_942e417ea2_439
                                                                            value_460 = _Cell(value_459)
                                                                            _stmt_stack[-1].append(value_460)
                                                                            value_461 = local_t2p_l358_0a0b7adb78_455
                                                                            value_462 = _Cell(value_461)
                                                                            _stmt_stack[-1].append(value_462)
                                                                            value_463 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_463)
                                                                            value_464 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_458, value_460, value_462, value_463)
                                                                        value_465 = local_t2p_l358_0a0b7adb78_455
                                                                        value_466 = value_465
                                                                    value_467 = _roots.keep(value_466)
                                            value_200()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_468():
                                                nonlocal local_t2p_l337_e2a8cb9c5b_193
                                                _stmt_stack.append([])
                                                try:
                                                    value_469 = local_t2p_l336_38fbb941ca_188.get()
                                                    _stmt_stack[-1].append(value_469)
                                                    value_470 = _Cell(value_469)
                                                    _stmt_stack[-1].append(value_470)
                                                    value_471 = local_t2p_l337_e2a8cb9c5b_193
                                                    value_472 = value_471 + 1.0
                                                    value_473 = _Cell(value_472)
                                                    _stmt_stack[-1].append(value_473)
                                                    value_474 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_470, value_473)
                                                    local_t2p_l337_e2a8cb9c5b_193 = value_474
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_468()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_196:
                                if value_196.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l359_4d42653e51_474 = _roots.bind(_Cell(value_196.value))
                                        with _roots.heap.statement_context:
                                            value_476 = None
                                            try:
                                                try:
                                                    def value_478():
                                                        nonlocal local_t2p_l337_e2a8cb9c5b_193
                                                        with _roots.heap.statement_context:
                                                            value_479 = local_t2p_l336_38fbb941ca_188.get()
                                                            _stmt_stack[-1].append(value_479)
                                                            value_480 = _Cell(value_479)
                                                            _stmt_stack[-1].append(value_480)
                                                            value_481 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_480)
                                                    value_478()
                                                except _Thrown as value_477:
                                                    if value_477.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l360_0fb3d2e78f_481 = _roots.bind(_Cell(value_477.value))
                                                    else:
                                                        raise
                                            except BaseException as value_477:
                                                value_476 = value_477
                                            if not isinstance(value_476, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_476):
                                                        pass
                                                except BaseException as value_477:
                                                    value_476 = value_477
                                            if value_476 is not None:
                                                raise value_476
                                        _stmt_stack.append([])
                                        try:
                                            value_483 = local_t2p_l359_4d42653e51_474.get()
                                            _stmt_stack[-1].append(value_483)
                                            raise _Thrown("_exception_e18b50ad06c684", value_483, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_196:
                            value_195 = value_196
                        if not isinstance(value_195, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_195):
                                    _stmt_stack.append([])
                                    try:
                                        value_484 = local_t2p_l336_38fbb941ca_188.get()
                                        _stmt_stack[-1].append(value_484)
                                        value_485 = _Cell(value_484)
                                        _stmt_stack[-1].append(value_485)
                                        value_486 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_485)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_196:
                                value_195 = value_196
                        if value_195 is not None:
                            raise value_195
            _stmt_stack.append([])
            try:
                value_487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_487)
                raise _Return(value_487)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1 = False
def fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3, local_t2p_l458_738c2d6f83_4, local_t2p_l459_f025a8fe43_5, local_t2p_l460_9b507ad7c4_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1, unit_7ec2e00a4d29
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        _linked_fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1 = True
    with state._heap.frame(state, (local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3, local_t2p_l458_738c2d6f83_4, local_t2p_l459_f025a8fe43_5, local_t2p_l460_9b507ad7c4_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l454_5c168e2a85_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l455_0676711305_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l456_b9221b7e47_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l460_9b507ad7c4_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l457_5c93c63624_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l458_738c2d6f83_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_fn_34779____196f88105b(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa = False
def fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa(state, local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, local_t2p_l652_5894f26a25_2, local_t2p_l653_07b27e793e_3, local_t2p_l654_678a640f03_4, local_t2p_l655_353af15445_5, local_t2p_l656_cd98ff9fb5_6, local_t2p_l657_7d4f4a1a81_7, local_t2p_l658_63d3135f75_8):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa, unit_408a44ecdc23, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa = True
    with state._heap.frame(state, (local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, local_t2p_l652_5894f26a25_2, local_t2p_l653_07b27e793e_3, local_t2p_l654_678a640f03_4, local_t2p_l655_353af15445_5, local_t2p_l656_cd98ff9fb5_6, local_t2p_l657_7d4f4a1a81_7, local_t2p_l658_63d3135f75_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l650_18d74559bc_0.get()
                        local_t2p_l659_baca5b472a_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l659_baca5b472a_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l659_baca5b472a_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "clearTimeout"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l660_4f8a1c8e3f_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l660_4f8a1c8e3f_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l659_baca5b472a_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l660_4f8a1c8e3f_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l661_e945fede9b_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l661_e945fede9b_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l661_e945fede9b_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l659_baca5b472a_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l660_4f8a1c8e3f_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l653_07b27e793e_3.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _roots.keep(_Vector([value_34], 1))
                            local_t2p_l662_a458eb8ed8_35 = _roots.bind(_Cell(value_35))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l662_a458eb8ed8_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l650_18d74559bc_0.get()
                                    local_t2p_l663_97fcd78a94_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l663_97fcd78a94_42)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l663_97fcd78a94_42
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = "setTimeout"
                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_45, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l664_0e5f0726fa_49 = value_49
                                    _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l663_97fcd78a94_42
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l664_0e5f0726fa_49
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_52, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    local_t2p_l665_f03452befc_55 = value_55
                                    _roots.scopes[-1].append(local_t2p_l665_f03452befc_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = local_t2p_l665_f03452befc_55
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l663_97fcd78a94_42
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = local_t2p_l664_0e5f0726fa_49
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_63 = _Cell("")
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell("()=>fn.apply(this,args)")
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell(False)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(True)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l657_7d4f4a1a81_7.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = local_t2p_l651_34cfb1359f_1.get()
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = local_t2p_l658_63d3135f75_8.get()
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        def value_74(capture0, capture1, capture2):
                                            def invoke(argument3, argument4, argument5, argument6):
                                                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_1743____30f0d2e10a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                            def clone():
                                                value_75 = capture0.get()
                                                value_76 = _storage._copy_e18b50ad06c684(value_75, True)
                                                value_77 = _Cell(value_76)
                                                value_78 = capture1.get()
                                                value_79 = _storage._copy_e18b50ad06c684(value_78, True)
                                                value_80 = _Cell(value_79)
                                                value_81 = capture2.get()
                                                value_82 = _storage._copy_e18b50ad06c684(value_81, True)
                                                value_83 = _Cell(value_82)
                                                return value_74(value_77, value_80, value_83)
                                            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_1743____30f0d2e10a, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_1743____30f0d2e10a), (state, capture0, capture1, capture2,))
                                        value_84 = _roots.keep(value_74(value_69, value_71, value_73))
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_63, value_64, value_65, value_66, value_67, value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l652_5894f26a25_2.get()
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _roots.keep(_Vector([value_87, value_89], 2))
                                        local_t2p_l666_e16dd55cc3_90 = _roots.bind(_Cell(value_90))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_92 = _roots.keep(local_t2p_l666_e16dd55cc3_90)
                                    value_93 = value_92
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_58, value_60, value_62, value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = value_95
                            local_t2p_l667_78a377b956_96 = value_96
                            _roots.scopes[-1].append(local_t2p_l667_78a377b956_96)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l653_07b27e793e_3.get()
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l667_78a377b956_96
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_99, value_101)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_103 = local_t2p_l667_78a377b956_96
                        value_104 = value_103
                    value_105 = _roots.keep(value_104)
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_106)
                return value_106
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc = False
def fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc(state, local_t2p_l668_105b601752_0, local_t2p_l669_b5eb9cb06d_1, local_t2p_l670_82db0306ec_2, local_t2p_l671_de96e09137_3, local_t2p_l672_cebd02ed0f_4, local_t2p_l673_c96414d41c_5, local_t2p_l674_d1ce2788bf_6, local_t2p_l675_4094721b58_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc, unit_de618a50001c
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc = True
    with state._heap.frame(state, (local_t2p_l668_105b601752_0, local_t2p_l669_b5eb9cb06d_1, local_t2p_l670_82db0306ec_2, local_t2p_l671_de96e09137_3, local_t2p_l672_cebd02ed0f_4, local_t2p_l673_c96414d41c_5, local_t2p_l674_d1ce2788bf_6, local_t2p_l675_4094721b58_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l668_105b601752_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l669_b5eb9cb06d_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l670_82db0306ec_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l671_de96e09137_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l675_4094721b58_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l672_cebd02ed0f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l673_c96414d41c_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l674_d1ce2788bf_6.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l675_4094721b58_7.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_29)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1(state, local_t2p_l676_0cbaeab165_0, local_t2p_l677_94601467aa_1, local_t2p_l678_6c87c6a3ff_2, local_t2p_l679_59386d15de_3, local_t2p_l680_60d4bff0cf_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1 = True
    with state._heap.frame(state, (local_t2p_l676_0cbaeab165_0, local_t2p_l677_94601467aa_1, local_t2p_l678_6c87c6a3ff_2, local_t2p_l679_59386d15de_3, local_t2p_l680_60d4bff0cf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l676_0cbaeab165_0.get()
                        local_t2p_l681_68a5fc9c41_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l681_68a5fc9c41_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l681_68a5fc9c41_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "clearTimeout"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l682_ba80ab6d2f_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l682_ba80ab6d2f_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l681_68a5fc9c41_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l682_ba80ab6d2f_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l683_80b808841d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l683_80b808841d_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l683_80b808841d_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l681_68a5fc9c41_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l682_ba80ab6d2f_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l677_94601467aa_1.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _roots.keep(_Vector([value_30], 1))
                            local_t2p_l684_6b13b4dad6_31 = _roots.bind(_Cell(value_31))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l684_6b13b4dad6_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_38)
                return value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_chunk_react_virtual_mjs_t2p_call_1780____cf9297286a(state, local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1, local_t2p_l687_bc56bf406b_2, local_t2p_l688_493fa9e565_3, local_t2p_l689_b1b645e8d3_4, local_t2p_l690_e5fb00f723_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1780____cf9297286a"
    with state._heap.frame(state, (local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1, local_t2p_l687_bc56bf406b_2, local_t2p_l688_493fa9e565_3, local_t2p_l689_b1b645e8d3_4, local_t2p_l690_e5fb00f723_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l685_bed57af6b0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l686_92366ffb5a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l690_e5fb00f723_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l687_bc56bf406b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l688_493fa9e565_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010 = False
def fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010(state, local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010 = True
    with state._heap.frame(state, (local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l730_a369769739_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l734_5594816b35_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l731_e461b371ea_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l732_e28acc78b3_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_2184____a9154b4d83(state, value_7, value_9, value_11, value_13)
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

_linked_fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7 = False
def fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7(state, local_t2p_l1254_322aa9bc6c_0, local_t2p_l1255_7c2e749da2_1, local_t2p_l1256_db7b8302ba_2, local_t2p_l1257_e4bec27cc2_3, local_t2p_l1258_ee2b8dadb8_4, local_t2p_l1259_a8d27df13c_5, local_t2p_l1260_54ede439a7_6, local_t2p_l1261_b8de300dd3_7, local_t2p_l1262_54f2257155_8, local_t2p_l1263_ded13b6c2a_9, local_t2p_l1264_205ab2dc4c_10, local_t2p_l1265_ed8f8ec145_11, local_t2p_l1266_4b898b4f34_12):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7"
    global _linked_fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7 = True
    with state._heap.frame(state, (local_t2p_l1254_322aa9bc6c_0, local_t2p_l1255_7c2e749da2_1, local_t2p_l1256_db7b8302ba_2, local_t2p_l1257_e4bec27cc2_3, local_t2p_l1258_ee2b8dadb8_4, local_t2p_l1259_a8d27df13c_5, local_t2p_l1260_54ede439a7_6, local_t2p_l1261_b8de300dd3_7, local_t2p_l1262_54f2257155_8, local_t2p_l1263_ded13b6c2a_9, local_t2p_l1264_205ab2dc4c_10, local_t2p_l1265_ed8f8ec145_11, local_t2p_l1266_4b898b4f34_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1266_4b898b4f34_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("targetWindow")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                value_20 = not (value_19)
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_25 = local_t2p_l1266_4b898b4f34_12.get()
                                local_t2p_l1267_d33e6ac9cb_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l1267_d33e6ac9cb_25)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_27 = "scrollState"
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                local_t2p_l1268_099379b84d_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l1268_099379b84d_28)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    local_t2p_l1269_3d3f5a42c0_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l1269_3d3f5a42c0_30)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l1267_d33e6ac9cb_25
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l1268_099379b84d_28
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l1269_3d3f5a42c0_30
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(True)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_33, value_35, value_37, value_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_40 = local_t2p_l1269_3d3f5a42c0_30
                                value_41 = value_40
                            value_42 = _roots.keep(value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l1266_4b898b4f34_12.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("rafId")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_48, value_50)
                value_52 = not (value_51)
                value_53 = value_52
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                if value_56:
                    try:
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_57)
                        return value_57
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
                        value_58 = local_t2p_l1266_4b898b4f34_12.get()
                        local_t2p_l1270_8ea8a6f395_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l1270_8ea8a6f395_58)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_60 = "rafId"
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                        local_t2p_l1271_b9456dd8da_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l1271_b9456dd8da_61)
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
                                    value_63 = local_t2p_l1266_4b898b4f34_12.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("targetWindow")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                                    _stmt_stack[-1].append(value_66)
                                    local_t2p_l1272_9f2f24446b_66 = value_66
                                    _roots.scopes[-1].append(local_t2p_l1272_9f2f24446b_66)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l1272_9f2f24446b_66
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = "requestAnimationFrame"
                                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_69, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    local_t2p_l1273_f9a4ae6046_73 = value_73
                                    _roots.scopes[-1].append(local_t2p_l1273_f9a4ae6046_73)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l1272_9f2f24446b_66
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = local_t2p_l1273_f9a4ae6046_73
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_76, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l1274_8901729a71_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l1274_8901729a71_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = local_t2p_l1274_8901729a71_79
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = local_t2p_l1272_9f2f24446b_66
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l1273_f9a4ae6046_73
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_87 = _Cell("")
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell("()=>{this.rafId=null;this.reconcileScroll()}")
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(False)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(True)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = local_t2p_l1254_322aa9bc6c_0.get()
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = local_t2p_l1266_4b898b4f34_12.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        def value_96(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_97 = capture0.get()
                                                value_98 = _Cell(value_97)
                                                value_99 = capture1.get()
                                                value_100 = _storage._copy_e18b50ad06c684(value_99, True)
                                                value_101 = _Cell(value_100)
                                                return value_96(value_98, value_101)
                                            return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e), (state, capture0, capture1,))
                                        value_102 = _roots.keep(value_96(value_93, value_95))
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_87, value_88, value_89, value_90, value_91, value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _roots.keep(_Vector([value_105], 1))
                                        local_t2p_l1275_9115866005_106 = _roots.bind(_Cell(value_106))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_108 = _roots.keep(local_t2p_l1275_9115866005_106)
                                    value_109 = value_108
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_82, value_84, value_86, value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = value_111
                            local_t2p_l1276_43936b19d9_112 = value_112
                            _roots.scopes[-1].append(local_t2p_l1276_43936b19d9_112)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_114 = local_t2p_l1270_8ea8a6f395_58
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l1271_b9456dd8da_61
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l1276_43936b19d9_112
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(True)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_115, value_117, value_119, value_120)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_122 = local_t2p_l1276_43936b19d9_112
                        value_123 = value_122
                    value_124 = _roots.keep(value_123)
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_125)
                return value_125
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2 = False
def fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2(state, local_t2p_l1291_6c83bfb5c3_0, local_t2p_l1292_b7f473c893_1, local_t2p_l1293_d1227a5353_2, local_t2p_l1294_54ab7f0ac5_3, local_t2p_l1295_bfe53dcffb_4, local_t2p_l1296_9c730cf0af_5, local_t2p_l1297_92a6578337_6, local_t2p_l1298_908198bfe8_7, local_t2p_l1299_edf5fcfe9a_8, local_t2p_l1300_e1827f414e_9, local_t2p_l1301_92099740ff_10, local_t2p_l1302_fa0bc6be84_11, local_t2p_l1303_885e366366_12):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2"
    global _linked_fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2 = True
    with state._heap.frame(state, (local_t2p_l1291_6c83bfb5c3_0, local_t2p_l1292_b7f473c893_1, local_t2p_l1293_d1227a5353_2, local_t2p_l1294_54ab7f0ac5_3, local_t2p_l1295_bfe53dcffb_4, local_t2p_l1296_9c730cf0af_5, local_t2p_l1297_92a6578337_6, local_t2p_l1298_908198bfe8_7, local_t2p_l1299_edf5fcfe9a_8, local_t2p_l1300_e1827f414e_9, local_t2p_l1301_92099740ff_10, local_t2p_l1302_fa0bc6be84_11, local_t2p_l1303_885e366366_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = _Cell("offsetInfo")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1304_72c49bd72d_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1304_72c49bd72d_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("targetOffset")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1305_e2e8581b30_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("STABLE_FRAMES")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l1306_3a991e7162_24 = value_24
                _roots.scopes[-1].append(local_t2p_l1306_3a991e7162_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = _Cell("targetChanged")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l1307_19d812566a_28 = value_28
                _roots.scopes[-1].append(local_t2p_l1307_19d812566a_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l1303_885e366366_12.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("scrollState")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                value_36 = not (value_35)
                value_37 = value_36
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                if value_40:
                    try:
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_41)
                        return value_41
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
                value_42 = local_t2p_l1303_885e366366_12.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("scrollElement")
                _stmt_stack[-1].append(value_44)
                value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                value_48 = not (value_47)
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    try:
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_53)
                        return value_53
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
                        value_54 = local_t2p_l1303_885e366366_12.get()
                        local_t2p_l1308_189a6aafe6_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l1308_189a6aafe6_54)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1308_189a6aafe6_54
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = "now"
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l1309_270e541cf8_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l1309_270e541cf8_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l1308_189a6aafe6_54
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l1309_270e541cf8_61
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l1310_3613d8cd44_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l1310_3613d8cd44_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = local_t2p_l1310_3613d8cd44_67
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l1308_189a6aafe6_54
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l1309_270e541cf8_61
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    with _roots.heap.scope_context:
                        try:
                            value_75 = _Vector([], 0)
                            local_t2p_l1311_97e8d11cca_75 = _roots.bind(_Cell(value_75))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_77 = _roots.keep(local_t2p_l1311_97e8d11cca_75)
                        value_78 = value_77
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = value_80
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l1303_885e366366_12.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("scrollState")
                _stmt_stack[-1].append(value_85)
                value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("startedAt")
                _stmt_stack[-1].append(value_88)
                value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_82, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = 5000.0
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_93,))
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("Gt")
                _stmt_stack[-1].append(value_96)
                value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_92, value_95, value_96)
                value_98 = value_97
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_98,))
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_100)
                if value_101:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_102 = local_t2p_l1303_885e366366_12.get()
                                local_t2p_l1312_27ee713011_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l1312_27ee713011_102)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_104 = "scrollState"
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                local_t2p_l1313_2e9ecc8816_105 = value_105
                                _roots.scopes[-1].append(local_t2p_l1313_2e9ecc8816_105)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    local_t2p_l1314_037bf3f312_107 = value_107
                                    _roots.scopes[-1].append(local_t2p_l1314_037bf3f312_107)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_109 = local_t2p_l1312_27ee713011_102
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l1313_2e9ecc8816_105
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l1314_037bf3f312_107
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(True)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_110, value_112, value_114, value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_117 = local_t2p_l1314_037bf3f312_107
                                value_118 = value_117
                            value_119 = _roots.keep(value_118)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_120)
                        return value_120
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
                value_121 = local_t2p_l1304_72c49bd72d_16
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l1303_885e366366_12.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell("scrollState")
                _stmt_stack[-1].append(value_125)
                value_126 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_124, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("index")
                _stmt_stack[-1].append(value_128)
                value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_130, value_132)
                value_134 = not (value_133)
                value_135 = value_134
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                if value_138:
                    with _roots.heap.scope_context:
                        try:
                            value_140 = local_t2p_l1303_885e366366_12.get()
                            local_t2p_l1315_6d85839cc5_140 = value_140
                            _roots.scopes[-1].append(local_t2p_l1315_6d85839cc5_140)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_142 = local_t2p_l1315_6d85839cc5_140
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = "getOffsetForIndex"
                            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_143, value_146)
                            _stmt_stack[-1].append(value_147)
                            local_t2p_l1316_94b83c0777_147 = value_147
                            _roots.scopes[-1].append(local_t2p_l1316_94b83c0777_147)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_149 = local_t2p_l1315_6d85839cc5_140
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = local_t2p_l1316_94b83c0777_147
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_150, value_152)
                            _stmt_stack[-1].append(value_153)
                            local_t2p_l1317_65ba9e4b78_153 = value_153
                            _roots.scopes[-1].append(local_t2p_l1317_65ba9e4b78_153)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_155 = local_t2p_l1317_65ba9e4b78_153
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = local_t2p_l1315_6d85839cc5_140
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = local_t2p_l1316_94b83c0777_147
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_161 = local_t2p_l1303_885e366366_12.get()
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell("scrollState")
                                _stmt_stack[-1].append(value_163)
                                value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_162, value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell("index")
                                _stmt_stack[-1].append(value_166)
                                value_167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_165, value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = local_t2p_l1303_885e366366_12.get()
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell("scrollState")
                                _stmt_stack[-1].append(value_171)
                                value_172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_170, value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell("align")
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_173, value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = _roots.keep(_Vector([value_168, value_176], 2))
                                local_t2p_l1318_7602cd944c_177 = _roots.bind(_Cell(value_177))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_179 = _roots.keep(local_t2p_l1318_7602cd944c_177)
                            value_180 = value_179
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_156, value_158, value_160, value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = value_182
                    value_139 = value_183
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_184 = 0.0
                            value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_184,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_186)
                        value_187 = value_186
                    value_139 = value_187
                value_188 = _Cell(value_139)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_122, value_188)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_190 = local_t2p_l1305_e2e8581b30_20.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = local_t2p_l1304_72c49bd72d_16
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_195)
                if value_196:
                    value_198 = local_t2p_l1304_72c49bd72d_16
                    value_199 = _Cell(value_198)
                    _stmt_stack[-1].append(value_199)
                    value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199)
                    _stmt_stack[-1].append(value_200)
                    value_201 = _Cell(value_200)
                    _stmt_stack[-1].append(value_201)
                    value_202 = 0.0
                    value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_202,))
                    _stmt_stack[-1].append(value_203)
                    value_204 = _Cell(value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_201, value_204)
                    _stmt_stack[-1].append(value_205)
                    value_197 = value_205
                else:
                    value_206 = local_t2p_l1303_885e366366_12.get()
                    _stmt_stack[-1].append(value_206)
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = _Cell("scrollState")
                    _stmt_stack[-1].append(value_208)
                    value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_207, value_208)
                    _stmt_stack[-1].append(value_209)
                    value_210 = _Cell(value_209)
                    _stmt_stack[-1].append(value_210)
                    value_211 = _Cell("lastTargetOffset")
                    _stmt_stack[-1].append(value_211)
                    value_212 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_210, value_211)
                    _stmt_stack[-1].append(value_212)
                    value_197 = value_212
                value_213 = _Cell(value_197)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_191, value_213)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_215 = local_t2p_l1306_3a991e7162_24
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = 1.0
                value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_217,))
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_216, value_219)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_221 = local_t2p_l1307_19d812566a_28
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = local_t2p_l1305_e2e8581b30_20.get()
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = local_t2p_l1303_885e366366_12.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("scrollState")
                _stmt_stack[-1].append(value_229)
                value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_228, value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell("lastTargetOffset")
                _stmt_stack[-1].append(value_232)
                value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_231, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_226, value_234)
                value_236 = not (value_235)
                value_237 = value_236
                value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_237,))
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_222, value_239)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_241 = local_t2p_l1307_19d812566a_28
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_244)
                        value_246 = not (value_245)
                        value_247 = value_246
                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                        _stmt_stack[-1].append(value_248)
                        local_t2p_l1319_8e6c12d567_248 = value_248
                        _roots.scopes[-1].append(local_t2p_l1319_8e6c12d567_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_250 = local_t2p_l1319_8e6c12d567_248
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_251)
                    if value_252:
                        value_254 = local_t2p_l1295_bfe53dcffb_4.get()
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_260 = local_t2p_l1305_e2e8581b30_20.get()
                                _stmt_stack[-1].append(value_260)
                                value_261 = _Cell(value_260)
                                _stmt_stack[-1].append(value_261)
                                value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = _Cell(value_262)
                                _stmt_stack[-1].append(value_263)
                                with _roots.heap.scope_context:
                                    try:
                                        value_264 = local_t2p_l1303_885e366366_12.get()
                                        local_t2p_l1320_0e63055124_264 = value_264
                                        _roots.scopes[-1].append(local_t2p_l1320_0e63055124_264)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_266 = local_t2p_l1320_0e63055124_264
                                        value_267 = _Cell(value_266)
                                        _stmt_stack[-1].append(value_267)
                                        value_268 = "getScrollOffset"
                                        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = _Cell(value_269)
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_267, value_270)
                                        _stmt_stack[-1].append(value_271)
                                        local_t2p_l1321_25514f801d_271 = value_271
                                        _roots.scopes[-1].append(local_t2p_l1321_25514f801d_271)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_273 = local_t2p_l1320_0e63055124_264
                                        value_274 = _Cell(value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = local_t2p_l1321_25514f801d_271
                                        value_276 = _Cell(value_275)
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_274, value_276)
                                        _stmt_stack[-1].append(value_277)
                                        local_t2p_l1322_756a391089_277 = value_277
                                        _roots.scopes[-1].append(local_t2p_l1322_756a391089_277)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_279 = local_t2p_l1322_756a391089_277
                                    value_280 = _Cell(value_279)
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = local_t2p_l1320_0e63055124_264
                                    value_282 = _Cell(value_281)
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = local_t2p_l1321_25514f801d_271
                                    value_284 = _Cell(value_283)
                                    _stmt_stack[-1].append(value_284)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_285 = _Vector([], 0)
                                            local_t2p_l1323_d093f98300_285 = _roots.bind(_Cell(value_285))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_287 = _roots.keep(local_t2p_l1323_d093f98300_285)
                                        value_288 = value_287
                                    value_289 = _Cell(value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_280, value_282, value_284, value_289)
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = value_290
                                value_292 = _Cell(value_291)
                                _stmt_stack[-1].append(value_292)
                                value_293 = _roots.keep(_Vector([value_263, value_292], 2))
                                local_t2p_l1324_4e4b2a8f03_293 = _roots.bind(_Cell(value_293))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_295 = _roots.keep(local_t2p_l1324_4e4b2a8f03_293)
                            value_296 = value_295
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell("approxEqual")
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell(True)
                        _stmt_stack[-1].append(value_299)
                        value_300 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_257, value_259, value_297, value_298, value_299)
                        _stmt_stack[-1].append(value_300)
                        value_253 = value_300
                    else:
                        value_301 = local_t2p_l1319_8e6c12d567_248
                        value_253 = value_301
                    value_302 = _roots.keep(value_253)
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_303)
                if value_304:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_305 = local_t2p_l1303_885e366366_12.get()
                                _stmt_stack[-1].append(value_305)
                                value_306 = _Cell(value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = _Cell("scrollState")
                                _stmt_stack[-1].append(value_307)
                                value_308 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_306, value_307)
                                _stmt_stack[-1].append(value_308)
                                local_t2p_l1325_1b71715160_308 = value_308
                                _roots.scopes[-1].append(local_t2p_l1325_1b71715160_308)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_310 = "stableFrames"
                                value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
                                local_t2p_l1326_d8536add1b_311 = value_311
                                _roots.scopes[-1].append(local_t2p_l1326_d8536add1b_311)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_313 = local_t2p_l1325_1b71715160_308
                                value_314 = _Cell(value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = local_t2p_l1326_d8536add1b_311
                                value_316 = _Cell(value_315)
                                _stmt_stack[-1].append(value_316)
                                value_317 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_314, value_316)
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_318)
                                _stmt_stack[-1].append(value_319)
                                local_t2p_l1327_535037eea0_319 = value_319
                                _roots.scopes[-1].append(local_t2p_l1327_535037eea0_319)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_321 = local_t2p_l1327_535037eea0_319
                                value_322 = _Cell(value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = _Cell(1.0)
                                _stmt_stack[-1].append(value_323)
                                value_324 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_322, value_323)
                                _stmt_stack[-1].append(value_324)
                                local_t2p_l1328_df27689e03_324 = value_324
                                _roots.scopes[-1].append(local_t2p_l1328_df27689e03_324)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_326 = local_t2p_l1325_1b71715160_308
                                value_327 = _Cell(value_326)
                                _stmt_stack[-1].append(value_327)
                                value_328 = local_t2p_l1326_d8536add1b_311
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = local_t2p_l1328_df27689e03_324
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                value_332 = _Cell(True)
                                _stmt_stack[-1].append(value_332)
                                value_333 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_327, value_329, value_331, value_332)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_334 = local_t2p_l1327_535037eea0_319
                            value_335 = value_334
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_336 = local_t2p_l1303_885e366366_12.get()
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell("scrollState")
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_337, value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell("stableFrames")
                        _stmt_stack[-1].append(value_341)
                        value_342 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_340, value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = local_t2p_l1306_3a991e7162_24
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345)
                        _stmt_stack[-1].append(value_346)
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell("Ge")
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_343, value_347, value_348)
                        value_350 = value_349
                        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_350,))
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_352)
                        if value_353:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_354 = local_t2p_l1303_885e366366_12.get()
                                        local_t2p_l1329_27b9b079a7_354 = value_354
                                        _roots.scopes[-1].append(local_t2p_l1329_27b9b079a7_354)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_356 = local_t2p_l1329_27b9b079a7_354
                                        value_357 = _Cell(value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = "getScrollOffset"
                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_358,))
                                        _stmt_stack[-1].append(value_359)
                                        value_360 = _Cell(value_359)
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_357, value_360)
                                        _stmt_stack[-1].append(value_361)
                                        local_t2p_l1330_c9453930cf_361 = value_361
                                        _roots.scopes[-1].append(local_t2p_l1330_c9453930cf_361)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_363 = local_t2p_l1329_27b9b079a7_354
                                        value_364 = _Cell(value_363)
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = local_t2p_l1330_c9453930cf_361
                                        value_366 = _Cell(value_365)
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_364, value_366)
                                        _stmt_stack[-1].append(value_367)
                                        local_t2p_l1331_4485f46601_367 = value_367
                                        _roots.scopes[-1].append(local_t2p_l1331_4485f46601_367)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_369 = local_t2p_l1331_4485f46601_367
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = local_t2p_l1329_27b9b079a7_354
                                    value_372 = _Cell(value_371)
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = local_t2p_l1330_c9453930cf_361
                                    value_374 = _Cell(value_373)
                                    _stmt_stack[-1].append(value_374)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_375 = _Vector([], 0)
                                            local_t2p_l1332_d3a753b02b_375 = _roots.bind(_Cell(value_375))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_377 = _roots.keep(local_t2p_l1332_d3a753b02b_375)
                                        value_378 = value_377
                                    value_379 = _Cell(value_378)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_370, value_372, value_374, value_379)
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = value_380
                                value_382 = _Cell(value_381)
                                _stmt_stack[-1].append(value_382)
                                value_383 = local_t2p_l1305_e2e8581b30_20.get()
                                _stmt_stack[-1].append(value_383)
                                value_384 = _Cell(value_383)
                                _stmt_stack[-1].append(value_384)
                                value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_384)
                                _stmt_stack[-1].append(value_385)
                                value_386 = _Cell(value_385)
                                _stmt_stack[-1].append(value_386)
                                value_387 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_382, value_386)
                                value_388 = not (value_387)
                                value_389 = value_388
                                value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_389,))
                                _stmt_stack[-1].append(value_390)
                                value_391 = _Cell(value_390)
                                _stmt_stack[-1].append(value_391)
                                value_392 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_391)
                                if value_392:
                                    with _roots.heap.statement_context:
                                        def value_393():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_394 = local_t2p_l1303_885e366366_12.get()
                                                    local_t2p_l1333_9295fcca58_394 = value_394
                                                    _roots.scopes[-1].append(local_t2p_l1333_9295fcca58_394)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_396 = local_t2p_l1333_9295fcca58_394
                                                    value_397 = _Cell(value_396)
                                                    _stmt_stack[-1].append(value_397)
                                                    value_398 = "_scrollToOffset"
                                                    value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_398,))
                                                    _stmt_stack[-1].append(value_399)
                                                    value_400 = _Cell(value_399)
                                                    _stmt_stack[-1].append(value_400)
                                                    value_401 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_397, value_400)
                                                    _stmt_stack[-1].append(value_401)
                                                    local_t2p_l1334_c303ee934b_401 = value_401
                                                    _roots.scopes[-1].append(local_t2p_l1334_c303ee934b_401)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_403 = local_t2p_l1333_9295fcca58_394
                                                    value_404 = _Cell(value_403)
                                                    _stmt_stack[-1].append(value_404)
                                                    value_405 = local_t2p_l1334_c303ee934b_401
                                                    value_406 = _Cell(value_405)
                                                    _stmt_stack[-1].append(value_406)
                                                    value_407 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_404, value_406)
                                                    _stmt_stack[-1].append(value_407)
                                                    local_t2p_l1335_3202cb875a_407 = value_407
                                                    _roots.scopes[-1].append(local_t2p_l1335_3202cb875a_407)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_409 = local_t2p_l1335_3202cb875a_407
                                                value_410 = _Cell(value_409)
                                                _stmt_stack[-1].append(value_410)
                                                value_411 = local_t2p_l1333_9295fcca58_394
                                                value_412 = _Cell(value_411)
                                                _stmt_stack[-1].append(value_412)
                                                value_413 = local_t2p_l1334_c303ee934b_401
                                                value_414 = _Cell(value_413)
                                                _stmt_stack[-1].append(value_414)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_415 = local_t2p_l1305_e2e8581b30_20.get()
                                                        _stmt_stack[-1].append(value_415)
                                                        value_416 = _Cell(value_415)
                                                        _stmt_stack[-1].append(value_416)
                                                        value_417 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_416)
                                                        _stmt_stack[-1].append(value_417)
                                                        value_418 = _Cell(value_417)
                                                        _stmt_stack[-1].append(value_418)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_419 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_419)
                                                                local_t2p_l1336_2c2947d66e_419 = value_419
                                                                _roots.scopes[-1].append(local_t2p_l1336_2c2947d66e_419)
                                                            with _roots.heap.statement_context:
                                                                value_421 = local_t2p_l1336_2c2947d66e_419
                                                                value_422 = _Cell(value_421)
                                                                _stmt_stack[-1].append(value_422)
                                                                value_423 = _Cell("adjustments")
                                                                _stmt_stack[-1].append(value_423)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_424 = 0.0
                                                                        value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_424,))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_426)
                                                                    value_427 = value_426
                                                                value_428 = _Cell(value_427)
                                                                _stmt_stack[-1].append(value_428)
                                                                value_429 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_422, value_423, value_428)
                                                            with _roots.heap.statement_context:
                                                                value_430 = local_t2p_l1336_2c2947d66e_419
                                                                value_431 = _Cell(value_430)
                                                                _stmt_stack[-1].append(value_431)
                                                                value_432 = _Cell("behavior")
                                                                _stmt_stack[-1].append(value_432)
                                                                value_433 = "auto"
                                                                value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_433,))
                                                                _stmt_stack[-1].append(value_434)
                                                                value_435 = _Cell(value_434)
                                                                _stmt_stack[-1].append(value_435)
                                                                value_436 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_431, value_432, value_435)
                                                            value_437 = local_t2p_l1336_2c2947d66e_419
                                                            value_438 = value_437
                                                        value_439 = _Cell(value_438)
                                                        _stmt_stack[-1].append(value_439)
                                                        value_440 = _roots.keep(_Vector([value_418, value_439], 2))
                                                        local_t2p_l1337_2c99b6794c_440 = _roots.bind(_Cell(value_440))
                                                    value_442 = _roots.keep(local_t2p_l1337_2c99b6794c_440)
                                                    value_443 = value_442
                                                value_444 = _Cell(value_443)
                                                _stmt_stack[-1].append(value_444)
                                                value_445 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_410, value_412, value_414, value_444)
                                                _stmt_stack[-1].append(value_445)
                                                value_446 = value_445
                                            return value_446
                                        value_447 = _roots.keep(value_393())
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_448 = local_t2p_l1303_885e366366_12.get()
                                        local_t2p_l1338_7ba322e636_448 = value_448
                                        _roots.scopes[-1].append(local_t2p_l1338_7ba322e636_448)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_450 = "scrollState"
                                        value_451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_450,))
                                        local_t2p_l1339_d829d05837_451 = value_451
                                        _roots.scopes[-1].append(local_t2p_l1339_d829d05837_451)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            local_t2p_l1340_856eb1152f_453 = value_453
                                            _roots.scopes[-1].append(local_t2p_l1340_856eb1152f_453)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_455 = local_t2p_l1338_7ba322e636_448
                                            value_456 = _Cell(value_455)
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = local_t2p_l1339_d829d05837_451
                                            value_458 = _Cell(value_457)
                                            _stmt_stack[-1].append(value_458)
                                            value_459 = local_t2p_l1340_856eb1152f_453
                                            value_460 = _Cell(value_459)
                                            _stmt_stack[-1].append(value_460)
                                            value_461 = _Cell(True)
                                            _stmt_stack[-1].append(value_461)
                                            value_462 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_456, value_458, value_460, value_461)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_463 = local_t2p_l1340_856eb1152f_453
                                        value_464 = value_463
                                    value_465 = _roots.keep(value_464)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_466)
                                return value_466
                            finally:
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
                            _stmt_stack.append([])
                            try:
                                value_467 = local_t2p_l1303_885e366366_12.get()
                                _stmt_stack[-1].append(value_467)
                                value_468 = _Cell(value_467)
                                _stmt_stack[-1].append(value_468)
                                value_469 = _Cell("scrollState")
                                _stmt_stack[-1].append(value_469)
                                value_470 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_468, value_469)
                                _stmt_stack[-1].append(value_470)
                                local_t2p_l1341_bd7abc058d_470 = value_470
                                _roots.scopes[-1].append(local_t2p_l1341_bd7abc058d_470)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_472 = "stableFrames"
                                value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_472,))
                                local_t2p_l1342_ce08cb95c6_473 = value_473
                                _roots.scopes[-1].append(local_t2p_l1342_ce08cb95c6_473)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_475 = 0.0
                                    value_476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_475,))
                                    local_t2p_l1343_5f626a2bcc_476 = value_476
                                    _roots.scopes[-1].append(local_t2p_l1343_5f626a2bcc_476)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_478 = local_t2p_l1341_bd7abc058d_470
                                    value_479 = _Cell(value_478)
                                    _stmt_stack[-1].append(value_479)
                                    value_480 = local_t2p_l1342_ce08cb95c6_473
                                    value_481 = _Cell(value_480)
                                    _stmt_stack[-1].append(value_481)
                                    value_482 = local_t2p_l1343_5f626a2bcc_476
                                    value_483 = _Cell(value_482)
                                    _stmt_stack[-1].append(value_483)
                                    value_484 = _Cell(True)
                                    _stmt_stack[-1].append(value_484)
                                    value_485 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_479, value_481, value_483, value_484)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_486 = local_t2p_l1343_5f626a2bcc_476
                                value_487 = value_486
                            value_488 = _roots.keep(value_487)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_489 = local_t2p_l1307_19d812566a_28
                        value_490 = _Cell(value_489)
                        _stmt_stack[-1].append(value_490)
                        value_491 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_490)
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell(value_491)
                        _stmt_stack[-1].append(value_492)
                        value_493 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_492)
                        if value_493:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_494 = _Cell("viewport")
                                    _stmt_stack[-1].append(value_494)
                                    value_495 = _Cell(False)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_494, value_495)
                                    _stmt_stack[-1].append(value_496)
                                    local_t2p_l1344_a1f778db97_496 = value_496
                                    _roots.scopes[-1].append(local_t2p_l1344_a1f778db97_496)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_498 = _Cell("distance")
                                    _stmt_stack[-1].append(value_498)
                                    value_499 = _Cell(False)
                                    _stmt_stack[-1].append(value_499)
                                    value_500 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_498, value_499)
                                    _stmt_stack[-1].append(value_500)
                                    local_t2p_l1345_5857ac74f1_500 = value_500
                                    _roots.scopes[-1].append(local_t2p_l1345_5857ac74f1_500)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_502 = _Cell("keepSmooth")
                                    _stmt_stack[-1].append(value_502)
                                    value_503 = _Cell(False)
                                    _stmt_stack[-1].append(value_503)
                                    value_504 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_502, value_503)
                                    _stmt_stack[-1].append(value_504)
                                    local_t2p_l1346_ad29a86e6d_504 = _roots.bind(_Cell(value_504))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_506 = local_t2p_l1344_a1f778db97_496
                                    value_507 = _Cell(value_506)
                                    _stmt_stack[-1].append(value_507)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_508():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_509 = local_t2p_l1303_885e366366_12.get()
                                                        local_t2p_l1347_9a48aa4f2f_509 = value_509
                                                        _roots.scopes[-1].append(local_t2p_l1347_9a48aa4f2f_509)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_511 = local_t2p_l1347_9a48aa4f2f_509
                                                        value_512 = _Cell(value_511)
                                                        _stmt_stack[-1].append(value_512)
                                                        value_513 = "getSize"
                                                        value_514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_513,))
                                                        _stmt_stack[-1].append(value_514)
                                                        value_515 = _Cell(value_514)
                                                        _stmt_stack[-1].append(value_515)
                                                        value_516 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_512, value_515)
                                                        _stmt_stack[-1].append(value_516)
                                                        local_t2p_l1348_742556e8e3_516 = value_516
                                                        _roots.scopes[-1].append(local_t2p_l1348_742556e8e3_516)
                                                    with _roots.heap.statement_context:
                                                        value_518 = local_t2p_l1347_9a48aa4f2f_509
                                                        value_519 = _Cell(value_518)
                                                        _stmt_stack[-1].append(value_519)
                                                        value_520 = local_t2p_l1348_742556e8e3_516
                                                        value_521 = _Cell(value_520)
                                                        _stmt_stack[-1].append(value_521)
                                                        value_522 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_519, value_521)
                                                        _stmt_stack[-1].append(value_522)
                                                        local_t2p_l1349_ff749b0420_522 = value_522
                                                        _roots.scopes[-1].append(local_t2p_l1349_ff749b0420_522)
                                                    value_524 = local_t2p_l1349_ff749b0420_522
                                                    value_525 = _Cell(value_524)
                                                    _stmt_stack[-1].append(value_525)
                                                    value_526 = local_t2p_l1347_9a48aa4f2f_509
                                                    value_527 = _Cell(value_526)
                                                    _stmt_stack[-1].append(value_527)
                                                    value_528 = local_t2p_l1348_742556e8e3_516
                                                    value_529 = _Cell(value_528)
                                                    _stmt_stack[-1].append(value_529)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_530 = _Vector([], 0)
                                                            local_t2p_l1350_ddfdc68450_530 = _roots.bind(_Cell(value_530))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_532 = _roots.keep(local_t2p_l1350_ddfdc68450_530)
                                                        value_533 = value_532
                                                    value_534 = _Cell(value_533)
                                                    _stmt_stack[-1].append(value_534)
                                                    value_535 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_525, value_527, value_529, value_534)
                                                    _stmt_stack[-1].append(value_535)
                                                    value_536 = value_535
                                                return value_536
                                            value_537 = _roots.keep(value_508())
                                            local_t2p_l1351_23c3010850_537 = value_537
                                            _roots.scopes[-1].append(local_t2p_l1351_23c3010850_537)
                                        value_539 = local_t2p_l1351_23c3010850_537
                                        value_540 = _Cell(value_539)
                                        _stmt_stack[-1].append(value_540)
                                        value_541 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_540)
                                        if value_541:
                                            value_543 = local_t2p_l1351_23c3010850_537
                                            value_542 = value_543
                                        else:
                                            value_544 = 600.0
                                            value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_544,))
                                            _stmt_stack[-1].append(value_545)
                                            value_542 = value_545
                                        value_546 = _roots.keep(value_542)
                                    value_547 = _Cell(value_546)
                                    _stmt_stack[-1].append(value_547)
                                    value_548 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_507, value_547)
                                with _roots.heap.statement_context:
                                    value_549 = local_t2p_l1345_5857ac74f1_500
                                    value_550 = _Cell(value_549)
                                    _stmt_stack[-1].append(value_550)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_551 = _Cell("Math")
                                            _stmt_stack[-1].append(value_551)
                                            value_552 = _Cell(True)
                                            _stmt_stack[-1].append(value_552)
                                            value_553 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_551, value_552)
                                            _stmt_stack[-1].append(value_553)
                                            local_t2p_l1352_e7558644dc_553 = value_553
                                            _roots.scopes[-1].append(local_t2p_l1352_e7558644dc_553)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_555 = local_t2p_l1352_e7558644dc_553
                                            value_556 = _Cell(value_555)
                                            _stmt_stack[-1].append(value_556)
                                            value_557 = "abs"
                                            value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_557,))
                                            _stmt_stack[-1].append(value_558)
                                            value_559 = _Cell(value_558)
                                            _stmt_stack[-1].append(value_559)
                                            value_560 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_556, value_559)
                                            _stmt_stack[-1].append(value_560)
                                            local_t2p_l1353_bd557e7b70_560 = value_560
                                            _roots.scopes[-1].append(local_t2p_l1353_bd557e7b70_560)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_562 = local_t2p_l1352_e7558644dc_553
                                            value_563 = _Cell(value_562)
                                            _stmt_stack[-1].append(value_563)
                                            value_564 = local_t2p_l1353_bd557e7b70_560
                                            value_565 = _Cell(value_564)
                                            _stmt_stack[-1].append(value_565)
                                            value_566 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_563, value_565)
                                            _stmt_stack[-1].append(value_566)
                                            local_t2p_l1354_a2d2b0bb8e_566 = value_566
                                            _roots.scopes[-1].append(local_t2p_l1354_a2d2b0bb8e_566)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_568 = local_t2p_l1354_a2d2b0bb8e_566
                                        value_569 = _Cell(value_568)
                                        _stmt_stack[-1].append(value_569)
                                        value_570 = local_t2p_l1352_e7558644dc_553
                                        value_571 = _Cell(value_570)
                                        _stmt_stack[-1].append(value_571)
                                        value_572 = local_t2p_l1353_bd557e7b70_560
                                        value_573 = _Cell(value_572)
                                        _stmt_stack[-1].append(value_573)
                                        def value_574():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_575 = local_t2p_l1305_e2e8581b30_20.get()
                                                    _stmt_stack[-1].append(value_575)
                                                    value_576 = _Cell(value_575)
                                                    _stmt_stack[-1].append(value_576)
                                                    value_577 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_576)
                                                    _stmt_stack[-1].append(value_577)
                                                    value_578 = _Cell(value_577)
                                                    _stmt_stack[-1].append(value_578)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_579 = local_t2p_l1303_885e366366_12.get()
                                                            local_t2p_l1355_cc238665f7_579 = value_579
                                                            _roots.scopes[-1].append(local_t2p_l1355_cc238665f7_579)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_581 = local_t2p_l1355_cc238665f7_579
                                                            value_582 = _Cell(value_581)
                                                            _stmt_stack[-1].append(value_582)
                                                            value_583 = "getScrollOffset"
                                                            value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
                                                            _stmt_stack[-1].append(value_584)
                                                            value_585 = _Cell(value_584)
                                                            _stmt_stack[-1].append(value_585)
                                                            value_586 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_582, value_585)
                                                            _stmt_stack[-1].append(value_586)
                                                            local_t2p_l1356_f950d85c5f_586 = value_586
                                                            _roots.scopes[-1].append(local_t2p_l1356_f950d85c5f_586)
                                                        with _roots.heap.statement_context:
                                                            value_588 = local_t2p_l1355_cc238665f7_579
                                                            value_589 = _Cell(value_588)
                                                            _stmt_stack[-1].append(value_589)
                                                            value_590 = local_t2p_l1356_f950d85c5f_586
                                                            value_591 = _Cell(value_590)
                                                            _stmt_stack[-1].append(value_591)
                                                            value_592 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_589, value_591)
                                                            _stmt_stack[-1].append(value_592)
                                                            local_t2p_l1357_64ca0be185_592 = value_592
                                                            _roots.scopes[-1].append(local_t2p_l1357_64ca0be185_592)
                                                        value_594 = local_t2p_l1357_64ca0be185_592
                                                        value_595 = _Cell(value_594)
                                                        _stmt_stack[-1].append(value_595)
                                                        value_596 = local_t2p_l1355_cc238665f7_579
                                                        value_597 = _Cell(value_596)
                                                        _stmt_stack[-1].append(value_597)
                                                        value_598 = local_t2p_l1356_f950d85c5f_586
                                                        value_599 = _Cell(value_598)
                                                        _stmt_stack[-1].append(value_599)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_600 = _Vector([], 0)
                                                                local_t2p_l1358_38189c236d_600 = _roots.bind(_Cell(value_600))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_602 = _roots.keep(local_t2p_l1358_38189c236d_600)
                                                            value_603 = value_602
                                                        value_604 = _Cell(value_603)
                                                        _stmt_stack[-1].append(value_604)
                                                        value_605 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_595, value_597, value_599, value_604)
                                                        _stmt_stack[-1].append(value_605)
                                                        value_606 = value_605
                                                    value_607 = _Cell(value_606)
                                                    _stmt_stack[-1].append(value_607)
                                                    value_608 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_578, value_607)
                                                    _stmt_stack[-1].append(value_608)
                                                    value_609 = _Cell(value_608)
                                                    _stmt_stack[-1].append(value_609)
                                                    value_610 = _roots.keep(_Vector([value_609], 1))
                                                    local_t2p_l1359_dba9e304f4_610 = _roots.bind(_Cell(value_610))
                                                value_612 = _roots.keep(local_t2p_l1359_dba9e304f4_610)
                                                value_613 = value_612
                                            return value_613
                                        value_614 = _roots.keep(value_574())
                                        value_615 = _Cell(value_614)
                                        _stmt_stack[-1].append(value_615)
                                        value_616 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_569, value_571, value_573, value_615)
                                        _stmt_stack[-1].append(value_616)
                                        value_617 = value_616
                                    value_618 = _Cell(value_617)
                                    _stmt_stack[-1].append(value_618)
                                    value_619 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_550, value_618)
                                _stmt_stack.append([])
                                try:
                                    value_620 = local_t2p_l1346_ad29a86e6d_504.get()
                                    _stmt_stack[-1].append(value_620)
                                    value_621 = _Cell(value_620)
                                    _stmt_stack[-1].append(value_621)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_622 = local_t2p_l1303_885e366366_12.get()
                                            _stmt_stack[-1].append(value_622)
                                            value_623 = _Cell(value_622)
                                            _stmt_stack[-1].append(value_623)
                                            value_624 = _Cell("scrollState")
                                            _stmt_stack[-1].append(value_624)
                                            value_625 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_623, value_624)
                                            _stmt_stack[-1].append(value_625)
                                            value_626 = _Cell(value_625)
                                            _stmt_stack[-1].append(value_626)
                                            value_627 = _Cell("behavior")
                                            _stmt_stack[-1].append(value_627)
                                            value_628 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_626, value_627)
                                            _stmt_stack[-1].append(value_628)
                                            value_629 = _Cell(value_628)
                                            _stmt_stack[-1].append(value_629)
                                            value_630 = "smooth"
                                            value_631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_630,))
                                            _stmt_stack[-1].append(value_631)
                                            value_632 = _Cell(value_631)
                                            _stmt_stack[-1].append(value_632)
                                            value_633 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_629, value_632)
                                            value_634 = value_633
                                            value_635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_634,))
                                            _stmt_stack[-1].append(value_635)
                                            local_t2p_l1360_d60e91241d_635 = value_635
                                            _roots.scopes[-1].append(local_t2p_l1360_d60e91241d_635)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_637 = local_t2p_l1360_d60e91241d_635
                                        value_638 = _Cell(value_637)
                                        _stmt_stack[-1].append(value_638)
                                        value_639 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_638)
                                        if value_639:
                                            value_641 = local_t2p_l1345_5857ac74f1_500
                                            value_642 = _Cell(value_641)
                                            _stmt_stack[-1].append(value_642)
                                            value_643 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_642)
                                            _stmt_stack[-1].append(value_643)
                                            value_644 = _Cell(value_643)
                                            _stmt_stack[-1].append(value_644)
                                            value_645 = local_t2p_l1344_a1f778db97_496
                                            value_646 = _Cell(value_645)
                                            _stmt_stack[-1].append(value_646)
                                            value_647 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_646)
                                            _stmt_stack[-1].append(value_647)
                                            value_648 = _Cell(value_647)
                                            _stmt_stack[-1].append(value_648)
                                            value_649 = _Cell("Gt")
                                            _stmt_stack[-1].append(value_649)
                                            value_650 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_644, value_648, value_649)
                                            value_651 = value_650
                                            value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_651,))
                                            _stmt_stack[-1].append(value_652)
                                            value_640 = value_652
                                        else:
                                            value_653 = local_t2p_l1360_d60e91241d_635
                                            value_640 = value_653
                                        value_654 = _roots.keep(value_640)
                                    value_655 = _Cell(value_654)
                                    _stmt_stack[-1].append(value_655)
                                    value_656 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_621, value_655)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_657 = local_t2p_l1303_885e366366_12.get()
                                            _stmt_stack[-1].append(value_657)
                                            value_658 = _Cell(value_657)
                                            _stmt_stack[-1].append(value_658)
                                            value_659 = _Cell("scrollState")
                                            _stmt_stack[-1].append(value_659)
                                            value_660 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_658, value_659)
                                            _stmt_stack[-1].append(value_660)
                                            local_t2p_l1361_81e2d0bbaa_660 = _roots.bind(_Cell(value_660))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_662 = "lastTargetOffset"
                                            value_663 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_662,))
                                            local_t2p_l1362_19ec6714a5_663 = _roots.bind(_Cell(value_663))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_665():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_666 = local_t2p_l1305_e2e8581b30_20.get()
                                                    _stmt_stack[-1].append(value_666)
                                                    value_667 = _Cell(value_666)
                                                    _stmt_stack[-1].append(value_667)
                                                    value_668 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_667)
                                                    _stmt_stack[-1].append(value_668)
                                                    local_t2p_l1363_a1cdd80621_668 = value_668
                                                    _roots.scopes[-1].append(local_t2p_l1363_a1cdd80621_668)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_670 = local_t2p_l1361_81e2d0bbaa_660.get()
                                                    _stmt_stack[-1].append(value_670)
                                                    value_671 = _Cell(value_670)
                                                    _stmt_stack[-1].append(value_671)
                                                    value_672 = local_t2p_l1362_19ec6714a5_663.get()
                                                    _stmt_stack[-1].append(value_672)
                                                    value_673 = _Cell(value_672)
                                                    _stmt_stack[-1].append(value_673)
                                                    value_674 = local_t2p_l1363_a1cdd80621_668
                                                    value_675 = _Cell(value_674)
                                                    _stmt_stack[-1].append(value_675)
                                                    value_676 = _Cell(True)
                                                    _stmt_stack[-1].append(value_676)
                                                    value_677 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_671, value_673, value_675, value_676)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_678 = local_t2p_l1363_a1cdd80621_668
                                                value_679 = value_678
                                            return value_679
                                        value_680 = _roots.keep(value_665())
                                        value_681 = value_680
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_682 = local_t2p_l1346_ad29a86e6d_504.get()
                                    _stmt_stack[-1].append(value_682)
                                    value_683 = _Cell(value_682)
                                    _stmt_stack[-1].append(value_683)
                                    value_684 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_683)
                                    _stmt_stack[-1].append(value_684)
                                    value_685 = _Cell(value_684)
                                    _stmt_stack[-1].append(value_685)
                                    value_686 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_685)
                                    value_687 = not (value_686)
                                    value_688 = value_687
                                    value_689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_688,))
                                    _stmt_stack[-1].append(value_689)
                                    value_690 = _Cell(value_689)
                                    _stmt_stack[-1].append(value_690)
                                    value_691 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_690)
                                    if value_691:
                                        def value_692():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_693 = local_t2p_l1303_885e366366_12.get()
                                                        _stmt_stack[-1].append(value_693)
                                                        value_694 = _Cell(value_693)
                                                        _stmt_stack[-1].append(value_694)
                                                        value_695 = _Cell("scrollState")
                                                        _stmt_stack[-1].append(value_695)
                                                        value_696 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_694, value_695)
                                                        _stmt_stack[-1].append(value_696)
                                                        local_t2p_l1364_02d590daf2_696 = value_696
                                                        _roots.scopes[-1].append(local_t2p_l1364_02d590daf2_696)
                                                    try:
                                                        value_698 = "behavior"
                                                        value_699 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_698,))
                                                        local_t2p_l1365_b7974e2deb_699 = value_699
                                                        _roots.scopes[-1].append(local_t2p_l1365_b7974e2deb_699)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_701 = "auto"
                                                            value_702 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_701,))
                                                            local_t2p_l1366_2ccc6e7158_702 = value_702
                                                            _roots.scopes[-1].append(local_t2p_l1366_2ccc6e7158_702)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_704 = local_t2p_l1364_02d590daf2_696
                                                            value_705 = _Cell(value_704)
                                                            _stmt_stack[-1].append(value_705)
                                                            value_706 = local_t2p_l1365_b7974e2deb_699
                                                            value_707 = _Cell(value_706)
                                                            _stmt_stack[-1].append(value_707)
                                                            value_708 = local_t2p_l1366_2ccc6e7158_702
                                                            value_709 = _Cell(value_708)
                                                            _stmt_stack[-1].append(value_709)
                                                            value_710 = _Cell(True)
                                                            _stmt_stack[-1].append(value_710)
                                                            value_711 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_705, value_707, value_709, value_710)
                                                        value_712 = local_t2p_l1366_2ccc6e7158_702
                                                        value_713 = value_712
                                                    value_714 = _roots.keep(value_713)
                                        value_692()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_715 = local_t2p_l1303_885e366366_12.get()
                                            local_t2p_l1367_ce48224e42_715 = value_715
                                            _roots.scopes[-1].append(local_t2p_l1367_ce48224e42_715)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_717 = local_t2p_l1367_ce48224e42_715
                                            value_718 = _Cell(value_717)
                                            _stmt_stack[-1].append(value_718)
                                            value_719 = "_scrollToOffset"
                                            value_720 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_719,))
                                            _stmt_stack[-1].append(value_720)
                                            value_721 = _Cell(value_720)
                                            _stmt_stack[-1].append(value_721)
                                            value_722 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_718, value_721)
                                            _stmt_stack[-1].append(value_722)
                                            local_t2p_l1368_9f37d3b063_722 = value_722
                                            _roots.scopes[-1].append(local_t2p_l1368_9f37d3b063_722)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_724 = local_t2p_l1367_ce48224e42_715
                                            value_725 = _Cell(value_724)
                                            _stmt_stack[-1].append(value_725)
                                            value_726 = local_t2p_l1368_9f37d3b063_722
                                            value_727 = _Cell(value_726)
                                            _stmt_stack[-1].append(value_727)
                                            value_728 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_725, value_727)
                                            _stmt_stack[-1].append(value_728)
                                            local_t2p_l1369_e6ab000651_728 = value_728
                                            _roots.scopes[-1].append(local_t2p_l1369_e6ab000651_728)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_730 = local_t2p_l1369_e6ab000651_728
                                        value_731 = _Cell(value_730)
                                        _stmt_stack[-1].append(value_731)
                                        value_732 = local_t2p_l1367_ce48224e42_715
                                        value_733 = _Cell(value_732)
                                        _stmt_stack[-1].append(value_733)
                                        value_734 = local_t2p_l1368_9f37d3b063_722
                                        value_735 = _Cell(value_734)
                                        _stmt_stack[-1].append(value_735)
                                        def value_736():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_737 = local_t2p_l1305_e2e8581b30_20.get()
                                                    _stmt_stack[-1].append(value_737)
                                                    value_738 = _Cell(value_737)
                                                    _stmt_stack[-1].append(value_738)
                                                    value_739 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_738)
                                                    _stmt_stack[-1].append(value_739)
                                                    value_740 = _Cell(value_739)
                                                    _stmt_stack[-1].append(value_740)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_741 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                            _stmt_stack[-1].append(value_741)
                                                            local_t2p_l1370_e51ccdc48c_741 = value_741
                                                            _roots.scopes[-1].append(local_t2p_l1370_e51ccdc48c_741)
                                                        with _roots.heap.statement_context:
                                                            value_743 = local_t2p_l1370_e51ccdc48c_741
                                                            value_744 = _Cell(value_743)
                                                            _stmt_stack[-1].append(value_744)
                                                            value_745 = _Cell("adjustments")
                                                            _stmt_stack[-1].append(value_745)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_746 = 0.0
                                                                    value_747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_746,))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_748)
                                                                value_749 = value_748
                                                            value_750 = _Cell(value_749)
                                                            _stmt_stack[-1].append(value_750)
                                                            value_751 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_744, value_745, value_750)
                                                        with _roots.heap.statement_context:
                                                            value_752 = local_t2p_l1370_e51ccdc48c_741
                                                            value_753 = _Cell(value_752)
                                                            _stmt_stack[-1].append(value_753)
                                                            value_754 = _Cell("behavior")
                                                            _stmt_stack[-1].append(value_754)
                                                            value_755 = local_t2p_l1346_ad29a86e6d_504.get()
                                                            _stmt_stack[-1].append(value_755)
                                                            value_756 = _Cell(value_755)
                                                            _stmt_stack[-1].append(value_756)
                                                            value_757 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_756)
                                                            _stmt_stack[-1].append(value_757)
                                                            value_758 = _Cell(value_757)
                                                            _stmt_stack[-1].append(value_758)
                                                            value_759 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_758)
                                                            if value_759:
                                                                value_761 = "smooth"
                                                                value_762 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_761,))
                                                                _stmt_stack[-1].append(value_762)
                                                                value_760 = value_762
                                                            else:
                                                                value_763 = "auto"
                                                                value_764 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_763,))
                                                                _stmt_stack[-1].append(value_764)
                                                                value_760 = value_764
                                                            value_765 = _Cell(value_760)
                                                            _stmt_stack[-1].append(value_765)
                                                            value_766 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_753, value_754, value_765)
                                                        value_767 = local_t2p_l1370_e51ccdc48c_741
                                                        value_768 = value_767
                                                    value_769 = _Cell(value_768)
                                                    _stmt_stack[-1].append(value_769)
                                                    value_770 = _roots.keep(_Vector([value_740, value_769], 2))
                                                    local_t2p_l1371_3aa010e72e_770 = _roots.bind(_Cell(value_770))
                                                value_772 = _roots.keep(local_t2p_l1371_3aa010e72e_770)
                                                value_773 = value_772
                                            return value_773
                                        value_774 = _roots.keep(value_736())
                                        value_775 = _Cell(value_774)
                                        _stmt_stack[-1].append(value_775)
                                        value_776 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_731, value_733, value_735, value_775)
                                        _stmt_stack[-1].append(value_776)
                                        value_777 = value_776
                        else:
                            pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_778 = local_t2p_l1303_885e366366_12.get()
                        local_t2p_l1372_b4130465be_778 = value_778
                        _roots.scopes[-1].append(local_t2p_l1372_b4130465be_778)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_780 = local_t2p_l1372_b4130465be_778
                        value_781 = _Cell(value_780)
                        _stmt_stack[-1].append(value_781)
                        value_782 = "scheduleScrollReconcile"
                        value_783 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_782,))
                        _stmt_stack[-1].append(value_783)
                        value_784 = _Cell(value_783)
                        _stmt_stack[-1].append(value_784)
                        value_785 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_781, value_784)
                        _stmt_stack[-1].append(value_785)
                        local_t2p_l1373_3dd7f02064_785 = value_785
                        _roots.scopes[-1].append(local_t2p_l1373_3dd7f02064_785)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_787 = local_t2p_l1372_b4130465be_778
                        value_788 = _Cell(value_787)
                        _stmt_stack[-1].append(value_788)
                        value_789 = local_t2p_l1373_3dd7f02064_785
                        value_790 = _Cell(value_789)
                        _stmt_stack[-1].append(value_790)
                        value_791 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_788, value_790)
                        _stmt_stack[-1].append(value_791)
                        local_t2p_l1374_66dc219c2c_791 = value_791
                        _roots.scopes[-1].append(local_t2p_l1374_66dc219c2c_791)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_793 = local_t2p_l1374_66dc219c2c_791
                    value_794 = _Cell(value_793)
                    _stmt_stack[-1].append(value_794)
                    value_795 = local_t2p_l1372_b4130465be_778
                    value_796 = _Cell(value_795)
                    _stmt_stack[-1].append(value_796)
                    value_797 = local_t2p_l1373_3dd7f02064_785
                    value_798 = _Cell(value_797)
                    _stmt_stack[-1].append(value_798)
                    with _roots.heap.scope_context:
                        try:
                            value_799 = _Vector([], 0)
                            local_t2p_l1375_ec670c2adc_799 = _roots.bind(_Cell(value_799))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_801 = _roots.keep(local_t2p_l1375_ec670c2adc_799)
                        value_802 = value_801
                    value_803 = _Cell(value_802)
                    _stmt_stack[-1].append(value_803)
                    value_804 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_794, value_796, value_798, value_803)
                    _stmt_stack[-1].append(value_804)
                    value_805 = value_804
            except (_Return, _Thrown) as _stmt_error:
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
                value_806 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_806)
                return value_806
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c = False
def fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c(state, local_t2p_l2043_6d6c4dfcc7_0, local_t2p_l2044_452e0118f2_1, local_t2p_l2045_ad1b40c91f_2, local_t2p_l2046_ee3d8f2565_3, local_t2p_l2047_e24c85f04c_4, local_t2p_l2048_d7dbde51e2_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c, unit_408a44ecdc23
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        _linked_fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c = True
    with state._heap.frame(state, (local_t2p_l2043_6d6c4dfcc7_0, local_t2p_l2044_452e0118f2_1, local_t2p_l2045_ad1b40c91f_2, local_t2p_l2046_ee3d8f2565_3, local_t2p_l2047_e24c85f04c_4, local_t2p_l2048_d7dbde51e2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2043_6d6c4dfcc7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2044_452e0118f2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2048_d7dbde51e2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2045_ad1b40c91f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2046_ee3d8f2565_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_fn_12992____b03c28d732(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019 = False
def fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019(state, local_t2p_l3040_8d4f556b85_0, local_t2p_l3041_22d1556d89_1, local_t2p_l3042_efd38612e3_2, local_t2p_l3043_9c24a53cc0_3, local_t2p_l3044_c0e9b8c411_4, local_t2p_l3045_dfdbda24a1_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019, unit_30ef3e2726d9
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        _linked_fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019 = True
    with state._heap.frame(state, (local_t2p_l3040_8d4f556b85_0, local_t2p_l3041_22d1556d89_1, local_t2p_l3042_efd38612e3_2, local_t2p_l3043_9c24a53cc0_3, local_t2p_l3044_c0e9b8c411_4, local_t2p_l3045_dfdbda24a1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3040_8d4f556b85_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3041_22d1556d89_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3045_dfdbda24a1_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3042_efd38612e3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3043_9c24a53cc0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024 = False
def fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024(state, local_t2p_l3073_c6859974d5_0, local_t2p_l3074_088d5522ce_1, local_t2p_l3075_6087d86eba_2, local_t2p_l3076_2d7ffab9e3_3, local_t2p_l3077_38f4d7bd52_4, local_t2p_l3078_560962236a_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024, unit_8ce6fe68a7a5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024 = True
    with state._heap.frame(state, (local_t2p_l3073_c6859974d5_0, local_t2p_l3074_088d5522ce_1, local_t2p_l3075_6087d86eba_2, local_t2p_l3076_2d7ffab9e3_3, local_t2p_l3077_38f4d7bd52_4, local_t2p_l3078_560962236a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3073_c6859974d5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3074_088d5522ce_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3078_560962236a_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3075_6087d86eba_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3076_2d7ffab9e3_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_fn_23254____1ea0548407(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9 = False
def fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9(state, local_t2p_l3498_c54e159bfa_0, local_t2p_l3499_8388715c64_1, local_t2p_l3500_b6a3384e51_2, local_t2p_l3501_7d55688a56_3, local_t2p_l3502_b90e8677f0_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9 = True
    with state._heap.frame(state, (local_t2p_l3498_c54e159bfa_0, local_t2p_l3499_8388715c64_1, local_t2p_l3500_b6a3384e51_2, local_t2p_l3501_7d55688a56_3, local_t2p_l3502_b90e8677f0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3502_b90e8677f0_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_7, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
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
