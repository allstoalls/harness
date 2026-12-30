# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_d593d51063 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d593d51063(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d593d51063"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d593d51063, unit_176a4f69985d, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8b118f05f99e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d593d51063:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d593d51063 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("storage")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l6_67104717c4_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("persistStorage")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l7_cf2c831fd4_12 = value_12
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l6_67104717c4_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_21 = local_t2p_l4_683efe3e44_3.get()
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _Cell(value_21)
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = _Cell(value_23)
                                        _stmt_stack[-1].append(value_24)
                                        def value_25():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_26 = _Vector([], 0)
                                                    local_t2p_l8_73d7c64049_26 = _roots.bind(_Cell(value_26))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_28 = _roots.keep(local_t2p_l8_73d7c64049_26)
                                                value_29 = value_28
                                            return value_29
                                        value_30 = _roots.keep(value_25())
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell("getStorage")
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(True)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_22, value_24, value_31, value_32, value_33)
                                        _stmt_stack[-1].append(value_34)
                                        local_t2p_l9_48b1474cb7_34 = value_34
                                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_34)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_36 = local_t2p_l6_67104717c4_8
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = local_t2p_l9_48b1474cb7_34
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_37, value_39)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_41 = local_t2p_l9_48b1474cb7_34
                                    value_42 = value_41
                                value_43 = _roots.keep(value_42)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_20:
                        if value_20.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l10_bfb1783f2d_43 = _roots.bind(_Cell(value_20.value))
                                _stmt_stack.append([])
                                try:
                                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_45)
                                    raise _Return(value_45)
                                except (_Return, _Thrown) as _stmt_error:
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
                            pass
                    except BaseException as value_20:
                        value_19 = value_20
                if value_19 is not None:
                    raise value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l7_cf2c831fd4_12
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l11_3de17e38ad_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l11_3de17e38ad_48
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("getItem")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("getItem")
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(1.0)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("")
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(True)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l5_b0cb50bf84_4.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l6_67104717c4_8
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        def value_62(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_63 = capture0.get()
                                value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                                value_65 = _Cell(value_64)
                                value_66 = capture1.get()
                                value_67 = _Cell(value_66)
                                return value_62(value_65, value_67)
                            return _Function(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026, invoke, clone, state._function_code(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_6b09ae9026), (state, capture0, capture1,))
                        value_68 = _roots.keep(value_62(value_59, value_61))
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_53, value_54, value_55, value_56, value_57, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_51, value_52, value_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l11_3de17e38ad_48
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("setItem")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("setItem")
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(2.0)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("")
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(False)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(True)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l5_b0cb50bf84_4.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l6_67104717c4_8
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        def value_85(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_86 = capture0.get()
                                value_87 = _storage._copy_e18b50ad06c684(value_86, True)
                                value_88 = _Cell(value_87)
                                value_89 = capture1.get()
                                value_90 = _Cell(value_89)
                                return value_85(value_88, value_90)
                            return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_8929334e8d), (state, capture0, capture1,))
                        value_91 = _roots.keep(value_85(value_82, value_84))
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_76, value_77, value_78, value_79, value_80, value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_74, value_75, value_94)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l11_3de17e38ad_48
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell("removeItem")
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell("removeItem")
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(1.0)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("")
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(False)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(True)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l6_67104717c4_8
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        def value_106(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_17501f1763(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_107 = capture0.get()
                                value_108 = _Cell(value_107)
                                return value_106(value_108)
                            return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_17501f1763, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_17501f1763), (state, capture0,))
                        value_109 = _roots.keep(value_106(value_105))
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_99, value_100, value_101, value_102, value_103, value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_97, value_98, value_112)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_114 = local_t2p_l11_3de17e38ad_48
                    value_115 = value_114
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l7_cf2c831fd4_12
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119)
                _stmt_stack[-1].append(value_120)
                raise _Return(value_120)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0f26ecc2d1 = True
    with state._heap.frame(state, (local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l42_cf6373f4d7_0.get()
                        local_t2p_l47_e24738c294_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l47_e24738c294_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "dispatch"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l48_6e13c3f6c3_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l47_e24738c294_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l48_6e13c3f6c3_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l49_dfa465f779_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l49_dfa465f779_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l47_e24738c294_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l48_6e13c3f6c3_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l50_a93244f920_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = _roots.keep(local_t2p_l50_a93244f920_27)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l46_1d7e83e9bb_4.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_30, value_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l50_a93244f920_27)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b = False
def fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b, unit_66cd12e18018, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e80fa3839b = True
    with state._heap.frame(state, (local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l85_d19e62c43f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l82_620cd159b2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l83_8862fa430a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l85_d19e62c43f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l85_d19e62c43f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_055019fb4a(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14 = False
def fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2, local_t2p_l264_f5e4a8caf5_3, local_t2p_l265_b22032509d_4, local_t2p_l266_fee92970db_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_d8d0bbb06088, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_da91eb4a14 = True
    with state._heap.frame(state, (local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1, local_t2p_l263_8a9df07565_2, local_t2p_l264_f5e4a8caf5_3, local_t2p_l265_b22032509d_4, local_t2p_l266_fee92970db_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("env")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                        if value_15:
                            value_17 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell("node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs")
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("env")
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("MODE")
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                            _stmt_stack[-1].append(value_26)
                            value_16 = value_26
                        else:
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = 0.0
                                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_29)
                                value_30 = value_29
                            value_16 = value_30
                        value_31 = _Cell(value_16)
                        _stmt_stack[-1].append(value_31)
                        value_32 = "production"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_31, value_34)
                        value_36 = not (value_35)
                        value_37 = value_36
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l267_652bd99482_38 = _roots.bind(_Cell(value_38))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_40 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_40:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l267_652bd99482_38.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                                    if value_43:
                                        def value_44():
                                            with _roots.heap.statement_context:
                                                value_45 = local_t2p_l266_fee92970db_5.get()
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = 0.0
                                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_46, value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = _Cell(value_50)
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _Cell("type")
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = _Cell(value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = "__setState"
                                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = _Cell(value_56)
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_54, value_57)
                                                value_59 = value_58
                                                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
                                                _stmt_stack[-1].append(value_60)
                                                local_t2p_l267_652bd99482_38.value = value_60
                                        value_44()
                                    else:
                                        def value_61():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_61()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l267_652bd99482_38.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                                    if value_64:
                                        def value_65():
                                            with _roots.heap.statement_context:
                                                value_66 = local_t2p_l261_2cf8e99793_0.get()
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = _Cell(value_68)
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_69)
                                                value_71 = not (value_70)
                                                value_72 = value_71
                                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                                                _stmt_stack[-1].append(value_73)
                                                local_t2p_l267_652bd99482_38.value = value_73
                                        value_65()
                                    else:
                                        def value_74():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_74()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l267_652bd99482_38.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_77)
                if value_78:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_79 = _Cell("console")
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(True)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_79, value_80)
                                _stmt_stack[-1].append(value_81)
                                local_t2p_l268_7121389634_81 = value_81
                                _roots.scopes[-1].append(local_t2p_l268_7121389634_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l268_7121389634_81
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = "warn"
                                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_84, value_87)
                                _stmt_stack[-1].append(value_88)
                                local_t2p_l269_2fffba3d24_88 = value_88
                                _roots.scopes[-1].append(local_t2p_l269_2fffba3d24_88)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l268_7121389634_81
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l269_2fffba3d24_88
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_91, value_93)
                                _stmt_stack[-1].append(value_94)
                                local_t2p_l270_e75ef8568a_94 = value_94
                                _roots.scopes[-1].append(local_t2p_l270_e75ef8568a_94)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_96 = local_t2p_l270_e75ef8568a_94
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = local_t2p_l268_7121389634_81
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l269_2fffba3d24_88
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            with _roots.heap.scope_context:
                                try:
                                    value_102 = "[zustand devtools middleware] \"__setState\" action type is reserved to set state from the devtools. Avoid using it."
                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                                    value_104 = _Cell(value_103)
                                    value_105 = _Vector([value_104], 1)
                                    local_t2p_l271_bf8de92c10_105 = _roots.bind(_Cell(value_105))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_107 = _roots.keep(local_t2p_l271_bf8de92c10_105)
                                value_108 = value_107
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_97, value_99, value_101, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = value_110
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_112 = True
                                    value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_112,))
                                    local_t2p_l272_de3e04135b_113 = value_113
                                    _roots.scopes[-1].append(local_t2p_l272_de3e04135b_113)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_115 = local_t2p_l261_2cf8e99793_0.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l272_de3e04135b_113
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_116, value_118)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_120 = local_t2p_l272_de3e04135b_113
                                value_121 = value_120
                            value_122 = _roots.keep(value_121)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_123 = local_t2p_l262_1a84a42345_1.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                with _roots.heap.scope_context:
                    try:
                        value_129 = _Vector([], 0)
                        local_t2p_l273_599ca134c8_129 = _roots.bind(_Cell(value_129))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_131 = _roots.keep(local_t2p_l273_599ca134c8_129)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l266_fee92970db_5.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_132, value_134)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_136 = _roots.keep(local_t2p_l273_599ca134c8_129)
                    value_137 = value_136
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("originalDispatch")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(True)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_126, value_128, value_138, value_139, value_140)
                _stmt_stack[-1].append(value_141)
            except (_Return, _Thrown) as _stmt_error:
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
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_142)
                return value_142
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a = False
def fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a(state, local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1, local_t2p_l310_3975a271aa_2, local_t2p_l311_53ad2dc0e0_3, local_t2p_l312_ab6f8b126c_4, local_t2p_l313_f74b5ddcdd_5, local_t2p_l314_1c638b37ab_6, local_t2p_l315_124c45f2b1_7, local_t2p_l316_152145f1e3_8):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_fb9a63c89a = True
    with state._heap.frame(state, (local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1, local_t2p_l310_3975a271aa_2, local_t2p_l311_53ad2dc0e0_3, local_t2p_l312_ab6f8b126c_4, local_t2p_l313_f74b5ddcdd_5, local_t2p_l314_1c638b37ab_6, local_t2p_l315_124c45f2b1_7, local_t2p_l316_152145f1e3_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l309_1a90556cb8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = 0.0
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_13, value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l312_ab6f8b126c_4.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        with _roots.heap.scope_context:
                            try:
                                value_30 = local_t2p_l316_152145f1e3_8.get()
                                value_31 = _Cell(value_30)
                                value_32 = _Vector([value_31], 1)
                                local_t2p_l317_421895d534_32 = _roots.bind(_Cell(value_32))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l317_421895d534_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("setStateFromDevtools")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_36, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = local_t2p_l311_53ad2dc0e0_3.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_43, value_45)
                        value_47 = value_46
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                        if value_50:
                            with _roots.heap.scope_context:
                                try:
                                    value_52 = 0.0
                                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_52,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_54)
                                value_55 = value_54
                            value_51 = value_55
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l311_53ad2dc0e0_3.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    local_t2p_l318_9016ab678c_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l318_9016ab678c_58)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l318_9016ab678c_58
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = "init"
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_61, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l319_55f9447d0a_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l319_55f9447d0a_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l318_9016ab678c_58
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l319_55f9447d0a_65
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_68, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l320_011cf9de93_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l320_011cf9de93_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = local_t2p_l320_011cf9de93_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l318_9016ab678c_58
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l319_55f9447d0a_65
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_79():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_80 = local_t2p_l308_3e54626ab3_0.get()
                                                    local_t2p_l321_fbd27d887b_80 = value_80
                                                    _roots.scopes[-1].append(local_t2p_l321_fbd27d887b_80)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_82 = local_t2p_l321_fbd27d887b_80
                                                    value_83 = _Cell(value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = "getState"
                                                    value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = _Cell(value_85)
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_83, value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    local_t2p_l322_de35ee4485_87 = value_87
                                                    _roots.scopes[-1].append(local_t2p_l322_de35ee4485_87)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_89 = local_t2p_l321_fbd27d887b_80
                                                    value_90 = _Cell(value_89)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = local_t2p_l322_de35ee4485_87
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_90, value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    local_t2p_l323_ed570822ba_93 = value_93
                                                    _roots.scopes[-1].append(local_t2p_l323_ed570822ba_93)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_95 = local_t2p_l323_ed570822ba_93
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = local_t2p_l321_fbd27d887b_80
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = local_t2p_l322_de35ee4485_87
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_101 = _Vector([], 0)
                                                        local_t2p_l324_b4cf9a5979_101 = _roots.bind(_Cell(value_101))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_103 = _roots.keep(local_t2p_l324_b4cf9a5979_101)
                                                    value_104 = value_103
                                                value_105 = _Cell(value_104)
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_96, value_98, value_100, value_105)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = value_106
                                            return value_107
                                        value_108 = _roots.keep(value_79())
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _roots.keep(_Vector([value_109], 1))
                                        local_t2p_l325_70cef00322_110 = _roots.bind(_Cell(value_110))
                                    value_112 = _roots.keep(local_t2p_l325_70cef00322_110)
                                    value_113 = value_112
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_74, value_76, value_78, value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = value_115
                            value_51 = value_116
                    try:
                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_117)
                        return value_117
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_118 = local_t2p_l312_ab6f8b126c_4.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l316_152145f1e3_8.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l309_1a90556cb8_1.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_125, value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _roots.keep(_Vector([value_131], 1))
                        local_t2p_l326_c078a6d1d4_132 = _roots.bind(_Cell(value_132))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_134 = _roots.keep(local_t2p_l326_c078a6d1d4_132)
                    value_135 = value_134
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("setStateFromDevtools")
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(True)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_121, value_123, value_136, value_137, value_138)
                _stmt_stack[-1].append(value_139)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = local_t2p_l311_53ad2dc0e0_3.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_143, value_145)
                value_147 = value_146
                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_147,))
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_149)
                if value_150:
                    with _roots.heap.scope_context:
                        try:
                            value_152 = 0.0
                            value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_152,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_154)
                        value_155 = value_154
                    value_151 = value_155
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_156 = local_t2p_l311_53ad2dc0e0_3.get()
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                            _stmt_stack[-1].append(value_158)
                            local_t2p_l327_e6eb69a503_158 = value_158
                            _roots.scopes[-1].append(local_t2p_l327_e6eb69a503_158)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_160 = local_t2p_l327_e6eb69a503_158
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = "init"
                            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_161, value_164)
                            _stmt_stack[-1].append(value_165)
                            local_t2p_l328_670452ffce_165 = value_165
                            _roots.scopes[-1].append(local_t2p_l328_670452ffce_165)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_167 = local_t2p_l327_e6eb69a503_158
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = local_t2p_l328_670452ffce_165
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_168, value_170)
                            _stmt_stack[-1].append(value_171)
                            local_t2p_l329_66e44cccec_171 = value_171
                            _roots.scopes[-1].append(local_t2p_l329_66e44cccec_171)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_173 = local_t2p_l329_66e44cccec_171
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = local_t2p_l327_e6eb69a503_158
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = local_t2p_l328_670452ffce_165
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_179 = state.global____npm_cache_packages_087394cbb9aede56c3_8cddb70353.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell("getTrackedConnectionState")
                                _stmt_stack[-1].append(value_181)
                                value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_180, value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_186 = local_t2p_l310_3975a271aa_2.get()
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187)
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = _Cell(value_188)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = _Cell("name")
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_189, value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = _Cell(value_191)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = _roots.keep(_Vector([value_192], 1))
                                        local_t2p_l330_a7a556d2e6_193 = _roots.bind(_Cell(value_193))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_195 = _roots.keep(local_t2p_l330_a7a556d2e6_193)
                                    value_196 = value_195
                                value_197 = _Cell(value_196)
                                _stmt_stack[-1].append(value_197)
                                value_198 = _Cell("getTrackedConnectionState")
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(True)
                                _stmt_stack[-1].append(value_199)
                                value_200 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_183, value_185, value_197, value_198, value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = _roots.keep(_Vector([value_201], 1))
                                local_t2p_l331_04a0b96ad3_202 = _roots.bind(_Cell(value_202))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_204 = _roots.keep(local_t2p_l331_04a0b96ad3_202)
                            value_205 = value_204
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_174, value_176, value_178, value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = value_207
                    value_151 = value_208
            except (_Return, _Thrown) as _stmt_error:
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
                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_209)
                return value_209
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_53efaff063 = False
def fn____npm_cache_packages_087394cbb9aede56c3_53efaff063(state, local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, local_t2p_l712_bf83713cf2_3, local_t2p_l713_5ca124dbfe_4, local_t2p_l714_8cfc59fefb_5, local_t2p_l715_cfe8407563_6):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_53efaff063"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_53efaff063, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_53efaff063:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_53efaff063 = True
    with state._heap.frame(state, (local_t2p_l709_b1faa52625_0, local_t2p_l710_4392852b6a_1, local_t2p_l711_e6ca9a797e_2, local_t2p_l712_bf83713cf2_3, local_t2p_l713_5ca124dbfe_4, local_t2p_l714_8cfc59fefb_5, local_t2p_l715_cfe8407563_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l710_4392852b6a_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l716_627dc18c6e_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l716_627dc18c6e_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l716_627dc18c6e_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "setItem"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l717_52e2ccf3b4_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l717_52e2ccf3b4_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l716_627dc18c6e_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l717_52e2ccf3b4_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l718_7619bdef54_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l718_7619bdef54_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l718_7619bdef54_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l716_627dc18c6e_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l717_52e2ccf3b4_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_31 = local_t2p_l714_8cfc59fefb_5.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(True)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_33, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l719_923b901014_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l719_923b901014_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l719_923b901014_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = "stringify"
                                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l720_5eb1284116_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l720_5eb1284116_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l719_923b901014_35
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l720_5eb1284116_42
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l721_7cc20d5e03_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l721_7cc20d5e03_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = local_t2p_l721_7cc20d5e03_48
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l719_923b901014_35
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l720_5eb1284116_42
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l715_cfe8407563_6.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = local_t2p_l709_b1faa52625_0.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_59, value_61)
                                        value_63 = value_62
                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                                        if value_66:
                                            def value_68():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_69 = 0.0
                                                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_69,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = value_71
                                                return value_72
                                            value_73 = _roots.keep(value_68())
                                            value_67 = value_73
                                        else:
                                            value_74 = local_t2p_l709_b1faa52625_0.get()
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell("replacer")
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_67 = value_77
                                        value_78 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _roots.keep(_Vector([value_57, value_78], 2))
                                        local_t2p_l722_eadf510c11_79 = _roots.bind(_Cell(value_79))
                                    value_81 = _roots.keep(local_t2p_l722_eadf510c11_79)
                                    value_82 = value_81
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = value_84
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _roots.keep(_Vector([value_32, value_86], 2))
                            local_t2p_l723_b1605f31d7_87 = _roots.bind(_Cell(value_87))
                        value_89 = _roots.keep(local_t2p_l723_b1605f31d7_87)
                        value_90 = value_89
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = value_92
                _roots.operands[0].append(value_93)
                return value_93
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929 = False
def fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929(state, local_t2p_l950_7de07bd2bf_0, local_t2p_l951_11288e5c97_1, local_t2p_l952_472874aa9d_2, local_t2p_l953_200146000a_3, local_t2p_l954_f29885f9c6_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929, unit_b37e5fdd30c9, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929 = True
    with state._heap.frame(state, (local_t2p_l950_7de07bd2bf_0, local_t2p_l951_11288e5c97_1, local_t2p_l952_472874aa9d_2, local_t2p_l953_200146000a_3, local_t2p_l954_f29885f9c6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l950_7de07bd2bf_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l954_f29885f9c6_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l951_11288e5c97_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l952_472874aa9d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l954_f29885f9c6_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_04f587f0e2(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0 = False
def fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0(state, local_t2p_l1243_5b54c06045_0, local_t2p_l1244_e0127f2446_1, local_t2p_l1245_da2743213b_2, local_t2p_l1246_5287da8115_3, local_t2p_l1247_0bd84eebd7_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0, unit_5e1635a7b8e7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_62f695b3d0 = True
    with state._heap.frame(state, (local_t2p_l1243_5b54c06045_0, local_t2p_l1244_e0127f2446_1, local_t2p_l1245_da2743213b_2, local_t2p_l1246_5287da8115_3, local_t2p_l1247_0bd84eebd7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1243_5b54c06045_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1247_0bd84eebd7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1244_e0127f2446_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1245_da2743213b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1247_0bd84eebd7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_997fb7a79f(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_352122946a = False
def fn____npm_cache_packages_087394cbb9aede56c3_352122946a(state, local_t2p_l1318_7602cd944c_0, local_t2p_l1319_8e6c12d567_1, local_t2p_l1320_0e63055124_2, local_t2p_l1321_25514f801d_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_352122946a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_352122946a, unit_51912b912434, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_352122946a:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_d as unit_51912b912434
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_352122946a = True
    with state._heap.frame(state, (local_t2p_l1318_7602cd944c_0, local_t2p_l1319_8e6c12d567_1, local_t2p_l1320_0e63055124_2, local_t2p_l1321_25514f801d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1321_25514f801d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1318_7602cd944c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1319_8e6c12d567_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1321_25514f801d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_0053d8c3ad(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc = False
def fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc(state, local_t2p_l1374_66dc219c2c_0, local_t2p_l1375_ec670c2adc_1, local_t2p_l1376_1843ceeb01_2, local_t2p_l1377_36a11e78b3_3, local_t2p_l1378_074fdf6454_4, local_t2p_l1379_4a04cc4616_5, local_t2p_l1380_0cf11bbdad_6):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc21e7e2cc = True
    with state._heap.frame(state, (local_t2p_l1374_66dc219c2c_0, local_t2p_l1375_ec670c2adc_1, local_t2p_l1376_1843ceeb01_2, local_t2p_l1377_36a11e78b3_3, local_t2p_l1378_074fdf6454_4, local_t2p_l1379_4a04cc4616_5, local_t2p_l1380_0cf11bbdad_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1375_ec670c2adc_1.get()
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
                        value_14 = local_t2p_l1379_4a04cc4616_5.get()
                        value_15 = _Cell(value_14)
                        value_16 = local_t2p_l1380_0cf11bbdad_6.get()
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_15, value_17], 2)
                        local_t2p_l1381_01a430b33d_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l1381_01a430b33d_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("savedSetState")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_26 = local_t2p_l1374_66dc219c2c_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        with _roots.heap.scope_context:
                            try:
                                value_32 = _Vector([], 0)
                                local_t2p_l1382_39d7107cdb_32 = _roots.bind(_Cell(value_32))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l1382_39d7107cdb_32)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("setItem")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_29, value_31, value_36, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
            try:
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
