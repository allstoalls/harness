# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_resource_0_mjs_t2p_top_6619____babe2c2e9a(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_6619____babe2c2e9a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_class_expression_573__5b333cdb3a = False
def fn_resource_0_mjs_t2p_class_expression_573__5b333cdb3a(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_573__5b333cdb3a"
    global _linked_fn_resource_0_mjs_t2p_class_expression_573__5b333cdb3a, unit_05b0e11c6767, unit_3d0c4d3b503e, unit_508c2b477129, unit_a28d0c353178, unit_ac2a4879f67a, unit_f3e69b8f1871, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_class_expression_573__5b333cdb3a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_class_expression_573__5b333cdb3a = True
    with state._heap.frame(state, (local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("ScriptRealmRegistry")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l270_e75ef8568a_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l270_e75ef8568a_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l268_7121389634_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("Service")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l271_bf8de92c10_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l271_bf8de92c10_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("ScriptRealmRegistry")
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l270_e75ef8568a_5
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l268_7121389634_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l269_2fffba3d24_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l271_bf8de92c10_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        def value_23(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6):
                                return unit_fbeb2080251a.fn_resource_0_mjs_t2p_construct_573____8dd094bf71(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_24 = capture0.get()
                                value_25 = _Cell(value_24)
                                value_26 = capture1.get()
                                value_27 = _Cell(value_26)
                                value_28 = capture2.get()
                                value_29 = _Cell(value_28)
                                value_30 = capture3.get()
                                value_31 = _storage._copy_1aae260824799b(value_30, True)
                                value_32 = _Cell(value_31)
                                return value_23(value_25, value_27, value_29, value_32)
                            return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_construct_573____8dd094bf71, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_construct_573____8dd094bf71), (state, capture0, capture1, capture2, capture3,))
                        value_33 = _roots.keep(value_23(value_16, value_18, value_20, value_22))
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l271_bf8de92c10_12
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_14, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l272_de3e04135b_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l272_de3e04135b_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l272_de3e04135b_37
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("prototype")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_40, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l273_599ca134c8_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l273_599ca134c8_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l273_599ca134c8_42
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("register")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("register")
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(2.0)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l270_e75ef8568a_5
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l268_7121389634_0.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l269_2fffba3d24_1.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l271_bf8de92c10_12
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        def value_57(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_802____63ca366f6c(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_58 = capture0.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture1.get()
                                value_61 = _Cell(value_60)
                                value_62 = capture2.get()
                                value_63 = _Cell(value_62)
                                value_64 = capture3.get()
                                value_65 = _storage._copy_1aae260824799b(value_64, True)
                                value_66 = _Cell(value_65)
                                return value_57(value_59, value_61, value_63, value_66)
                            return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_802____63ca366f6c, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_802____63ca366f6c), (state, capture0, capture1, capture2, capture3,))
                        value_67 = _roots.keep(value_57(value_50, value_52, value_54, value_56))
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_47, value_48, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_45, value_46, value_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l273_599ca134c8_42
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("create")
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("create")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(2.0)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l270_e75ef8568a_5
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l268_7121389634_0.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l269_2fffba3d24_1.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        def value_83(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_508c2b477129.fn_resource_0_mjs_t2p_async_method_1100____32feb5b8db(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_84 = capture0.get()
                                value_85 = _Cell(value_84)
                                value_86 = capture1.get()
                                value_87 = _Cell(value_86)
                                value_88 = capture2.get()
                                value_89 = _Cell(value_88)
                                return value_83(value_85, value_87, value_89)
                            return _Function(unit_508c2b477129.fn_resource_0_mjs_t2p_async_method_1100____32feb5b8db, invoke, clone, state._function_code(unit_508c2b477129.fn_resource_0_mjs_t2p_async_method_1100____32feb5b8db), (state, capture0, capture1, capture2,))
                        value_90 = _roots.keep(value_83(value_78, value_80, value_82))
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAsyncFunction_71437____738c0ca80b(state, value_75, value_76, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_73, value_74, value_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l270_e75ef8568a_5
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l272_de3e04135b_37
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = local_t2p_l272_de3e04135b_37
                    value_101 = value_100
                _roots.operands[0].append(value_101)
                return value_101
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667 = False
def fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667(state, local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2, local_t2p_l352_a99d0414e6_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667 = True
    with state._heap.frame(state, (local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2, local_t2p_l352_a99d0414e6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l352_a99d0414e6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l352_a99d0414e6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4 = False
def fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4(state, local_t2p_l718_7619bdef54_0, local_t2p_l719_923b901014_1, local_t2p_l720_5eb1284116_2, local_t2p_l721_7cc20d5e03_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4, unit_4c2ce7d21b60, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4 = True
    with state._heap.frame(state, (local_t2p_l718_7619bdef54_0, local_t2p_l719_923b901014_1, local_t2p_l720_5eb1284116_2, local_t2p_l721_7cc20d5e03_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l721_7cc20d5e03_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("entries_2454")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("entries")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l721_7cc20d5e03_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("descriptors_2747")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("descriptors")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l721_7cc20d5e03_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l718_7619bdef54_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l719_923b901014_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l720_5eb1284116_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_async_2401_2462_2486__1a0788b670(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_25(value_27, value_29, value_31)
                    return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_async_2401_2462_2486__1a0788b670, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_async_2401_2462_2486__1a0788b670), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_25(value_20, value_22, value_24))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed = False
def fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed(state, local_t2p_l812_8be75d12a9_0, local_t2p_l813_c80be2be52_1, local_t2p_l814_96e50a172b_2, local_t2p_l815_2b5c5f8886_3, local_t2p_l816_7a38bb7514_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed"
    global _linked_fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed = True
    with state._heap.frame(state, (local_t2p_l812_8be75d12a9_0, local_t2p_l813_c80be2be52_1, local_t2p_l814_96e50a172b_2, local_t2p_l815_2b5c5f8886_3, local_t2p_l816_7a38bb7514_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l813_c80be2be52_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l817_3c945fe32a_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l817_3c945fe32a_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("finish")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_9, value_11, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_4346____5577fb5796 = False
def fn_resource_0_mjs_t2p_call_4346____5577fb5796(state, local_t2p_l1056_07a6cac437_0, local_t2p_l1057_38a370793d_1, local_t2p_l1058_45c2ad1b1e_2, local_t2p_l1059_28710943fe_3, local_t2p_l1060_b52a25be5c_4):
    "Generated function: fn_resource_0_mjs_t2p_call_4346____5577fb5796"
    global _linked_fn_resource_0_mjs_t2p_call_4346____5577fb5796, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_4346____5577fb5796:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_4346____5577fb5796 = True
    with state._heap.frame(state, (local_t2p_l1056_07a6cac437_0, local_t2p_l1057_38a370793d_1, local_t2p_l1058_45c2ad1b1e_2, local_t2p_l1059_28710943fe_3, local_t2p_l1060_b52a25be5c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1056_07a6cac437_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1057_38a370793d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1058_45c2ad1b1e_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1059_28710943fe_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_method_4346____398ba53a0f(state, value_7, value_9, value_11, value_13)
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

_linked_fn_resource_0_mjs_t2p_call_6840____dfe4ecadcc = False
def fn_resource_0_mjs_t2p_call_6840____dfe4ecadcc(state, local_t2p_l1259_a8d27df13c_0, local_t2p_l1260_54ede439a7_1, local_t2p_l1261_b8de300dd3_2, local_t2p_l1262_54f2257155_3):
    "Generated function: fn_resource_0_mjs_t2p_call_6840____dfe4ecadcc"
    global _linked_fn_resource_0_mjs_t2p_call_6840____dfe4ecadcc, unit_05b0e11c6767, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_6840____dfe4ecadcc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_6840____dfe4ecadcc = True
    with state._heap.frame(state, (local_t2p_l1259_a8d27df13c_0, local_t2p_l1260_54ede439a7_1, local_t2p_l1261_b8de300dd3_2, local_t2p_l1262_54f2257155_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1262_54f2257155_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1259_a8d27df13c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1260_54ede439a7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1262_54f2257155_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_6840____aaea4cda6b(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_construct_7726____b701984a6f = False
def fn_resource_0_mjs_t2p_construct_7726____b701984a6f(state, local_t2p_l1378_074fdf6454_0, local_t2p_l1379_4a04cc4616_1, local_t2p_l1380_0cf11bbdad_2, local_t2p_l1381_01a430b33d_3, local_t2p_l1382_39d7107cdb_4):
    "Generated function: fn_resource_0_mjs_t2p_construct_7726____b701984a6f"
    global _linked_fn_resource_0_mjs_t2p_construct_7726____b701984a6f, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_construct_7726____b701984a6f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_construct_7726____b701984a6f = True
    with state._heap.frame(state, (local_t2p_l1378_074fdf6454_0, local_t2p_l1379_4a04cc4616_1, local_t2p_l1380_0cf11bbdad_2, local_t2p_l1381_01a430b33d_3, local_t2p_l1382_39d7107cdb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1378_074fdf6454_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1380_0cf11bbdad_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1379_4a04cc4616_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1381_01a430b33d_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1382_39d7107cdb_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_ctor_7726____d93cf8665f(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_resource_0_mjs_t2p_call_10690____b4a57b8069 = False
def fn_resource_0_mjs_t2p_call_10690____b4a57b8069(state, local_t2p_l1614_dc3e676bc8_0, local_t2p_l1615_5019fb7d16_1, local_t2p_l1616_53e1bde191_2, local_t2p_l1617_f1611a09e7_3, local_t2p_l1618_0b7ee226e5_4):
    "Generated function: fn_resource_0_mjs_t2p_call_10690____b4a57b8069"
    global _linked_fn_resource_0_mjs_t2p_call_10690____b4a57b8069, unit_8bbb157562b1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_10690____b4a57b8069:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_10690____b4a57b8069 = True
    with state._heap.frame(state, (local_t2p_l1614_dc3e676bc8_0, local_t2p_l1615_5019fb7d16_1, local_t2p_l1616_53e1bde191_2, local_t2p_l1617_f1611a09e7_3, local_t2p_l1618_0b7ee226e5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1614_dc3e676bc8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1615_5019fb7d16_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1616_53e1bde191_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1617_f1611a09e7_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1618_0b7ee226e5_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a75de213592d.fn_resource_0_mjs_t2p_method_10690____659a5cd6cc(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_method_10755____c4e56848ee = False
def fn_resource_0_mjs_t2p_method_10755____c4e56848ee(state, local_t2p_l1636_4c9d6a5726_0, local_t2p_l1637_e0c92e45a2_1, local_t2p_l1638_d4f7f28a68_2, local_t2p_l1639_87f990c5d2_3, local_t2p_l1640_8725a5edfe_4, local_t2p_l1641_809b853bb8_5):
    "Generated function: fn_resource_0_mjs_t2p_method_10755____c4e56848ee"
    global _linked_fn_resource_0_mjs_t2p_method_10755____c4e56848ee, unit_05b0e11c6767, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_10755____c4e56848ee:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_10755____c4e56848ee = True
    with state._heap.frame(state, (local_t2p_l1636_4c9d6a5726_0, local_t2p_l1637_e0c92e45a2_1, local_t2p_l1638_d4f7f28a68_2, local_t2p_l1639_87f990c5d2_3, local_t2p_l1640_8725a5edfe_4, local_t2p_l1641_809b853bb8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("record")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1642_fac0e2f49c_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1642_fac0e2f49c_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1642_fac0e2f49c_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l1639_87f990c5d2_3.get()
                        local_t2p_l1643_d4ad2a95d2_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1643_d4ad2a95d2_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1643_d4ad2a95d2_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "factoryRecord"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1644_911c238d9f_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1644_911c238d9f_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1643_d4ad2a95d2_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1644_911c238d9f_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l1645_351ce8d156_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l1645_351ce8d156_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l1645_351ce8d156_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1643_d4ad2a95d2_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1644_911c238d9f_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l1640_8725a5edfe_4.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_35], 1)
                            local_t2p_l1646_078e8ba391_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l1646_078e8ba391_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_29, value_31, value_33, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_45 = local_t2p_l1642_fac0e2f49c_9
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("listeners")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l1647_caa9f391ae_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l1647_caa9f391ae_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l1647_caa9f391ae_50
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = "add"
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_53, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l1648_8c5590b543_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l1648_8c5590b543_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l1647_caa9f391ae_50
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l1648_8c5590b543_57
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_60, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l1649_35b3f8847f_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l1649_35b3f8847f_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = local_t2p_l1649_35b3f8847f_63
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l1647_caa9f391ae_50
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l1648_8c5590b543_57
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    with _roots.heap.scope_context:
                        try:
                            value_71 = local_t2p_l1641_809b853bb8_5.get()
                            value_72 = _Cell(value_71)
                            value_73 = _Vector([value_72], 1)
                            local_t2p_l1650_2056037574_73 = _roots.bind(_Cell(value_73))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l1650_2056037574_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_66, value_68, value_70, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = _Cell("")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(0.0)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("()=>{record.listeners.delete(listener)}")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(False)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(True)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l1636_4c9d6a5726_0.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l1641_809b853bb8_5.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l1642_fac0e2f49c_9
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                def value_91(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_10862____949218ec7a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_92 = capture0.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture1.get()
                        value_95 = _storage._copy_1aae260824799b(value_94, True)
                        value_96 = _Cell(value_95)
                        value_97 = capture2.get()
                        value_98 = _Cell(value_97)
                        return value_91(value_93, value_96, value_98)
                    return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_10862____949218ec7a, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_call_10862____949218ec7a), (state, capture0, capture1, capture2,))
                value_99 = _roots.keep(value_91(value_86, value_88, value_90))
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_80, value_81, value_82, value_83, value_84, value_100)
                _stmt_stack[-1].append(value_101)
                _roots.operands[0].append(value_101)
                return value_101
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_102)
                return value_102
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_10755____d0013682be = False
def fn_resource_0_mjs_t2p_call_10755____d0013682be(state, local_t2p_l1651_c6cff4643a_0, local_t2p_l1652_9702237bc9_1, local_t2p_l1653_8a65f493a7_2, local_t2p_l1654_2f434f69d8_3, local_t2p_l1655_2e621b3027_4):
    "Generated function: fn_resource_0_mjs_t2p_call_10755____d0013682be"
    global _linked_fn_resource_0_mjs_t2p_call_10755____d0013682be, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_10755____d0013682be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_10755____d0013682be = True
    with state._heap.frame(state, (local_t2p_l1651_c6cff4643a_0, local_t2p_l1652_9702237bc9_1, local_t2p_l1653_8a65f493a7_2, local_t2p_l1654_2f434f69d8_3, local_t2p_l1655_2e621b3027_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1651_c6cff4643a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1652_9702237bc9_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1653_8a65f493a7_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1654_2f434f69d8_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1655_2e621b3027_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1655_2e621b3027_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_resource_0_mjs_t2p_method_10755____c4e56848ee(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_14315____34f06a4da7 = False
def fn_resource_0_mjs_t2p_call_14315____34f06a4da7(state, local_t2p_l1755_fd2098fd46_0, local_t2p_l1756_25fbec2ec3_1, local_t2p_l1757_1d9acc1885_2, local_t2p_l1758_fe53652931_3, local_t2p_l1759_d77ab98d2b_4):
    "Generated function: fn_resource_0_mjs_t2p_call_14315____34f06a4da7"
    global _linked_fn_resource_0_mjs_t2p_call_14315____34f06a4da7, unit_8bbb157562b1, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_14315____34f06a4da7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_14315____34f06a4da7 = True
    with state._heap.frame(state, (local_t2p_l1755_fd2098fd46_0, local_t2p_l1756_25fbec2ec3_1, local_t2p_l1757_1d9acc1885_2, local_t2p_l1758_fe53652931_3, local_t2p_l1759_d77ab98d2b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1755_fd2098fd46_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1759_d77ab98d2b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1756_25fbec2ec3_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1757_1d9acc1885_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1759_d77ab98d2b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1759_d77ab98d2b_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_14315____f78da085fa(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_15362____5c42598d8a = False
def fn_resource_0_mjs_t2p_method_15362____5c42598d8a(state, local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1, local_t2p_l2072_1a51a01082_2, local_t2p_l2073_d9ae32f1cd_3, local_t2p_l2074_aa09c032c7_4):
    "Generated function: fn_resource_0_mjs_t2p_method_15362____5c42598d8a"
    global _linked_fn_resource_0_mjs_t2p_method_15362____5c42598d8a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_15362____5c42598d8a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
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
        _linked_fn_resource_0_mjs_t2p_method_15362____5c42598d8a = True
    with state._heap.frame(state, (local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1, local_t2p_l2072_1a51a01082_2, local_t2p_l2073_d9ae32f1cd_3, local_t2p_l2074_aa09c032c7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("rec")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2075_a1551d4a7a_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2075_a1551d4a7a_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("kind")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2076_9111a9729a_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("heads")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2077_098d73c45b_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("seenCells")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2078_8b5896a18e_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2075_a1551d4a7a_8
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l2073_d9ae32f1cd_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("records")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l2079_8512047026_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l2079_8512047026_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l2079_8512047026_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "get"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_30, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l2080_34b6c3a29c_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l2080_34b6c3a29c_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2079_8512047026_27
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l2080_34b6c3a29c_34
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l2081_91e746e817_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l2081_91e746e817_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l2081_91e746e817_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l2079_8512047026_27
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l2080_34b6c3a29c_34
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        try:
                            value_48 = local_t2p_l2074_aa09c032c7_4.get()
                            value_49 = _Cell(value_48)
                            value_50 = _Vector([value_49], 1)
                            local_t2p_l2082_b133ec412f_50 = _roots.bind(_Cell(value_50))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l2082_b133ec412f_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_43, value_45, value_47, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_59 = local_t2p_l2075_a1551d4a7a_8
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l2083_eb28528119_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l2083_eb28528119_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l2083_eb28528119_61
                    value_64 = value_63.tag
                    value_65 = value_64 == 0
                    value_66 = value_65
                    if not value_65:
                        value_67 = local_t2p_l2083_eb28528119_61
                        value_68 = value_67.tag
                        value_69 = value_68 == 1
                        value_66 = value_69
                    if value_66:
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_71)
                        value_70 = value_71
                    else:
                        value_72 = local_t2p_l2083_eb28528119_61
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("spec")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_70 = value_75
                    value_76 = _roots.keep(value_70)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_77)
                value_79 = not (value_78)
                value_80 = value_79
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_80,))
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_82)
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l2071_b6da5a1728_1.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                        _stmt_stack[-1].append(value_86)
                        raise _Return(value_86)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l2076_9111a9729a_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l2075_a1551d4a7a_8
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("spec")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("kind")
                _stmt_stack[-1].append(value_96)
                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_98)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_100 = local_t2p_l2076_9111a9729a_12.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = "chain"
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_104,))
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_103, value_106)
                value_108 = value_107
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_108,))
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_110)
                if value_111:
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l2075_a1551d4a7a_8
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("entries")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_115, value_116)
                        _stmt_stack[-1].append(value_117)
                        raise _Return(value_117)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_118 = local_t2p_l2077_098d73c45b_16.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                with _roots.heap.scope_context:
                    try:
                        value_120 = _Vector([], 0)
                        local_t2p_l2084_d8c24e59da_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l2084_d8c24e59da_120)
                    value_123 = value_122
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_126)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_128 = local_t2p_l2078_8b5896a18e_20.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("Set")
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(True)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_130, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                with _roots.heap.scope_context:
                    try:
                        value_134 = _Vector([], 0)
                        local_t2p_l2085_1636a98ccb_134 = _roots.bind(_Cell(value_134))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_136 = _roots.keep(local_t2p_l2085_1636a98ccb_134)
                    value_137 = value_136
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_133, value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_140)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_142 = local_t2p_l2075_a1551d4a7a_8
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell("entries")
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_145, value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l2086_1afdb1e639_149 = _roots.bind(_Cell(value_149))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l2086_1afdb1e639_149.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(0.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_152, value_153)
                        local_t2p_l2087_7ab6240dc0_154 = value_154
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_156 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_158 = local_t2p_l2087_7ab6240dc0_154
                                            value_159 = value_158 >= 0.0
                                            value_160 = value_159
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_160:
                                            break
                                        try:
                                            def value_161():
                                                nonlocal local_t2p_l2087_7ab6240dc0_154
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_162 = local_t2p_l2086_1afdb1e639_149.get()
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = _Cell(value_162)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = local_t2p_l2087_7ab6240dc0_154
                                                        value_165 = _Cell(value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_163, value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        local_t2p_l2088_c9c74dd12a_166 = value_166
                                                        _roots.scopes[-1].append(local_t2p_l2088_c9c74dd12a_166)
                                                    with _roots.heap.statement_context:
                                                        value_168 = _Cell("cell")
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = _Cell(False)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_168, value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        local_t2p_l2089_45b0b1a2e8_170 = value_170
                                                        _roots.scopes[-1].append(local_t2p_l2089_45b0b1a2e8_170)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_172 = local_t2p_l2073_d9ae32f1cd_3.get()
                                                                _stmt_stack[-1].append(value_172)
                                                                value_173 = _Cell(value_172)
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = _Cell("abdicated")
                                                                _stmt_stack[-1].append(value_174)
                                                                value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_173, value_174)
                                                                _stmt_stack[-1].append(value_175)
                                                                local_t2p_l2090_40d09093cb_175 = value_175
                                                                _roots.scopes[-1].append(local_t2p_l2090_40d09093cb_175)
                                                            with _roots.heap.statement_context:
                                                                value_177 = local_t2p_l2090_40d09093cb_175
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = "has"
                                                                value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_179,))
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = _Cell(value_180)
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_178, value_181)
                                                                _stmt_stack[-1].append(value_182)
                                                                local_t2p_l2091_43a546c83e_182 = value_182
                                                                _roots.scopes[-1].append(local_t2p_l2091_43a546c83e_182)
                                                            with _roots.heap.statement_context:
                                                                value_184 = local_t2p_l2090_40d09093cb_175
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = local_t2p_l2091_43a546c83e_182
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_185, value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                local_t2p_l2092_76ee652a21_188 = value_188
                                                                _roots.scopes[-1].append(local_t2p_l2092_76ee652a21_188)
                                                            value_190 = local_t2p_l2092_76ee652a21_188
                                                            value_191 = _Cell(value_190)
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = local_t2p_l2090_40d09093cb_175
                                                            value_193 = _Cell(value_192)
                                                            _stmt_stack[-1].append(value_193)
                                                            value_194 = local_t2p_l2091_43a546c83e_182
                                                            value_195 = _Cell(value_194)
                                                            _stmt_stack[-1].append(value_195)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_196 = local_t2p_l2088_c9c74dd12a_166
                                                                    value_197 = _Cell(value_196)
                                                                    value_198 = _Vector([value_197], 1)
                                                                    local_t2p_l2093_ff2a4a20bf_198 = _roots.bind(_Cell(value_198))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_200 = _roots.keep(local_t2p_l2093_ff2a4a20bf_198)
                                                                value_201 = value_200
                                                            value_202 = _Cell(value_201)
                                                            _stmt_stack[-1].append(value_202)
                                                            value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_191, value_193, value_195, value_202)
                                                            _stmt_stack[-1].append(value_203)
                                                            value_204 = value_203
                                                        value_205 = _Cell(value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_205)
                                                        if value_206:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_207 = local_t2p_l2089_45b0b1a2e8_170
                                                        value_208 = _Cell(value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = local_t2p_l2076_9111a9729a_12.get()
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = _Cell(value_209)
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = _Cell(value_211)
                                                        _stmt_stack[-1].append(value_212)
                                                        value_213 = "keyed"
                                                        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_213,))
                                                        _stmt_stack[-1].append(value_214)
                                                        value_215 = _Cell(value_214)
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_212, value_215)
                                                        value_217 = value_216
                                                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_217,))
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = _Cell(value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_219)
                                                        if value_220:
                                                            value_222 = local_t2p_l2088_c9c74dd12a_166
                                                            value_223 = _Cell(value_222)
                                                            _stmt_stack[-1].append(value_223)
                                                            value_224 = _Cell("options")
                                                            _stmt_stack[-1].append(value_224)
                                                            value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_223, value_224)
                                                            _stmt_stack[-1].append(value_225)
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = _Cell("key")
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_226, value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_221 = value_228
                                                        else:
                                                            value_229 = local_t2p_l2076_9111a9729a_12.get()
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = _Cell(value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            value_233 = "list"
                                                            value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_233,))
                                                            _stmt_stack[-1].append(value_234)
                                                            value_235 = _Cell(value_234)
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_232, value_235)
                                                            value_237 = value_236
                                                            value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_237,))
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = _Cell(value_238)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_239)
                                                            if value_240:
                                                                value_242 = local_t2p_l2088_c9c74dd12a_166
                                                                value_243 = _Cell(value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = _Cell("options")
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_243, value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = _Cell(value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = _Cell("id")
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_246, value_247)
                                                                _stmt_stack[-1].append(value_248)
                                                                value_241 = value_248
                                                            else:
                                                                value_249 = local_t2p_l2076_9111a9729a_12.get()
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell(value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = "hoc"
                                                                value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_253,))
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_252, value_255)
                                                                value_257 = value_256
                                                                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_257,))
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_259)
                                                                if value_260:
                                                                    value_262 = local_t2p_l2072_1a51a01082_2.get()
                                                                    _stmt_stack[-1].append(value_262)
                                                                    value_263 = _Cell(value_262)
                                                                    _stmt_stack[-1].append(value_263)
                                                                    value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                                                                    _stmt_stack[-1].append(value_264)
                                                                    value_265 = _Cell(value_264)
                                                                    _stmt_stack[-1].append(value_265)
                                                                    value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                    _stmt_stack[-1].append(value_266)
                                                                    value_267 = _Cell(value_266)
                                                                    _stmt_stack[-1].append(value_267)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_268 = local_t2p_l2088_c9c74dd12a_166
                                                                            value_269 = _Cell(value_268)
                                                                            value_270 = _Vector([value_269], 1)
                                                                            local_t2p_l2094_42c33c169c_270 = _roots.bind(_Cell(value_270))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_272 = _roots.keep(local_t2p_l2094_42c33c169c_270)
                                                                        value_273 = value_272
                                                                    value_274 = _Cell(value_273)
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = _Cell("hocCell")
                                                                    _stmt_stack[-1].append(value_275)
                                                                    value_276 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_276)
                                                                    value_277 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_265, value_267, value_274, value_275, value_276)
                                                                    _stmt_stack[-1].append(value_277)
                                                                    value_261 = value_277
                                                                else:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_278 = 0.0
                                                                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_278,))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                        _stmt_stack[-1].append(value_280)
                                                                        value_281 = value_280
                                                                    value_261 = value_281
                                                                value_241 = value_261
                                                            value_221 = value_241
                                                        value_282 = _Cell(value_221)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_208, value_282)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_284 = local_t2p_l2078_8b5896a18e_20.get()
                                                                _stmt_stack[-1].append(value_284)
                                                                value_285 = _Cell(value_284)
                                                                _stmt_stack[-1].append(value_285)
                                                                value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285)
                                                                _stmt_stack[-1].append(value_286)
                                                                local_t2p_l2095_3d3e3e9249_286 = value_286
                                                                _roots.scopes[-1].append(local_t2p_l2095_3d3e3e9249_286)
                                                            with _roots.heap.statement_context:
                                                                value_288 = local_t2p_l2095_3d3e3e9249_286
                                                                value_289 = _Cell(value_288)
                                                                _stmt_stack[-1].append(value_289)
                                                                value_290 = "has"
                                                                value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_290,))
                                                                _stmt_stack[-1].append(value_291)
                                                                value_292 = _Cell(value_291)
                                                                _stmt_stack[-1].append(value_292)
                                                                value_293 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_289, value_292)
                                                                _stmt_stack[-1].append(value_293)
                                                                local_t2p_l2096_4af9f99203_293 = value_293
                                                                _roots.scopes[-1].append(local_t2p_l2096_4af9f99203_293)
                                                            with _roots.heap.statement_context:
                                                                value_295 = local_t2p_l2095_3d3e3e9249_286
                                                                value_296 = _Cell(value_295)
                                                                _stmt_stack[-1].append(value_296)
                                                                value_297 = local_t2p_l2096_4af9f99203_293
                                                                value_298 = _Cell(value_297)
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_296, value_298)
                                                                _stmt_stack[-1].append(value_299)
                                                                local_t2p_l2097_bcef4ff140_299 = value_299
                                                                _roots.scopes[-1].append(local_t2p_l2097_bcef4ff140_299)
                                                            value_301 = local_t2p_l2097_bcef4ff140_299
                                                            value_302 = _Cell(value_301)
                                                            _stmt_stack[-1].append(value_302)
                                                            value_303 = local_t2p_l2095_3d3e3e9249_286
                                                            value_304 = _Cell(value_303)
                                                            _stmt_stack[-1].append(value_304)
                                                            value_305 = local_t2p_l2096_4af9f99203_293
                                                            value_306 = _Cell(value_305)
                                                            _stmt_stack[-1].append(value_306)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_307 = local_t2p_l2089_45b0b1a2e8_170
                                                                    value_308 = _Cell(value_307)
                                                                    _stmt_stack[-1].append(value_308)
                                                                    value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308)
                                                                    _stmt_stack[-1].append(value_309)
                                                                    value_310 = _Cell(value_309)
                                                                    _stmt_stack[-1].append(value_310)
                                                                    value_311 = _roots.keep(_Vector([value_310], 1))
                                                                    local_t2p_l2098_c450038df6_311 = _roots.bind(_Cell(value_311))
                                                                value_313 = _roots.keep(local_t2p_l2098_c450038df6_311)
                                                                value_314 = value_313
                                                            value_315 = _Cell(value_314)
                                                            _stmt_stack[-1].append(value_315)
                                                            value_316 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_302, value_304, value_306, value_315)
                                                            _stmt_stack[-1].append(value_316)
                                                            value_317 = value_316
                                                        value_318 = _Cell(value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_318)
                                                        if value_319:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_320 = local_t2p_l2078_8b5896a18e_20.get()
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = _Cell(value_320)
                                                                _stmt_stack[-1].append(value_321)
                                                                value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321)
                                                                _stmt_stack[-1].append(value_322)
                                                                local_t2p_l2099_6c4d28240f_322 = value_322
                                                                _roots.scopes[-1].append(local_t2p_l2099_6c4d28240f_322)
                                                            with _roots.heap.statement_context:
                                                                value_324 = local_t2p_l2099_6c4d28240f_322
                                                                value_325 = _Cell(value_324)
                                                                _stmt_stack[-1].append(value_325)
                                                                value_326 = "add"
                                                                value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_326,))
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = _Cell(value_327)
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_325, value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                local_t2p_l2100_975617c521_329 = value_329
                                                                _roots.scopes[-1].append(local_t2p_l2100_975617c521_329)
                                                            with _roots.heap.statement_context:
                                                                value_331 = local_t2p_l2099_6c4d28240f_322
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = local_t2p_l2100_975617c521_329
                                                                value_334 = _Cell(value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_332, value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                local_t2p_l2101_1e0f983156_335 = value_335
                                                                _roots.scopes[-1].append(local_t2p_l2101_1e0f983156_335)
                                                            value_337 = local_t2p_l2101_1e0f983156_335
                                                            value_338 = _Cell(value_337)
                                                            _stmt_stack[-1].append(value_338)
                                                            value_339 = local_t2p_l2099_6c4d28240f_322
                                                            value_340 = _Cell(value_339)
                                                            _stmt_stack[-1].append(value_340)
                                                            value_341 = local_t2p_l2100_975617c521_329
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_343 = local_t2p_l2089_45b0b1a2e8_170
                                                                    value_344 = _Cell(value_343)
                                                                    _stmt_stack[-1].append(value_344)
                                                                    value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344)
                                                                    _stmt_stack[-1].append(value_345)
                                                                    value_346 = _Cell(value_345)
                                                                    _stmt_stack[-1].append(value_346)
                                                                    value_347 = _roots.keep(_Vector([value_346], 1))
                                                                    local_t2p_l2102_2598e014ed_347 = _roots.bind(_Cell(value_347))
                                                                value_349 = _roots.keep(local_t2p_l2102_2598e014ed_347)
                                                                value_350 = value_349
                                                            value_351 = _Cell(value_350)
                                                            _stmt_stack[-1].append(value_351)
                                                            value_352 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_338, value_340, value_342, value_351)
                                                            _stmt_stack[-1].append(value_352)
                                                            value_353 = value_352
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_354 = local_t2p_l2077_098d73c45b_16.get()
                                                                _stmt_stack[-1].append(value_354)
                                                                value_355 = _Cell(value_354)
                                                                _stmt_stack[-1].append(value_355)
                                                                value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355)
                                                                _stmt_stack[-1].append(value_356)
                                                                local_t2p_l2103_5cfb7cc800_356 = value_356
                                                                _roots.scopes[-1].append(local_t2p_l2103_5cfb7cc800_356)
                                                            with _roots.heap.statement_context:
                                                                value_358 = local_t2p_l2103_5cfb7cc800_356
                                                                value_359 = _Cell(value_358)
                                                                _stmt_stack[-1].append(value_359)
                                                                value_360 = "push"
                                                                value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_360,))
                                                                _stmt_stack[-1].append(value_361)
                                                                value_362 = _Cell(value_361)
                                                                _stmt_stack[-1].append(value_362)
                                                                value_363 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_359, value_362)
                                                                _stmt_stack[-1].append(value_363)
                                                                local_t2p_l2104_b1b175acc2_363 = value_363
                                                                _roots.scopes[-1].append(local_t2p_l2104_b1b175acc2_363)
                                                            with _roots.heap.statement_context:
                                                                value_365 = local_t2p_l2103_5cfb7cc800_356
                                                                value_366 = _Cell(value_365)
                                                                _stmt_stack[-1].append(value_366)
                                                                value_367 = local_t2p_l2104_b1b175acc2_363
                                                                value_368 = _Cell(value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_366, value_368)
                                                                _stmt_stack[-1].append(value_369)
                                                                local_t2p_l2105_801448df85_369 = value_369
                                                                _roots.scopes[-1].append(local_t2p_l2105_801448df85_369)
                                                            value_371 = local_t2p_l2105_801448df85_369
                                                            value_372 = _Cell(value_371)
                                                            _stmt_stack[-1].append(value_372)
                                                            value_373 = local_t2p_l2103_5cfb7cc800_356
                                                            value_374 = _Cell(value_373)
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = local_t2p_l2104_b1b175acc2_363
                                                            value_376 = _Cell(value_375)
                                                            _stmt_stack[-1].append(value_376)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_377 = local_t2p_l2088_c9c74dd12a_166
                                                                    value_378 = _Cell(value_377)
                                                                    value_379 = _Vector([value_378], 1)
                                                                    local_t2p_l2106_051697abad_379 = _roots.bind(_Cell(value_379))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_381 = _roots.keep(local_t2p_l2106_051697abad_379)
                                                                value_382 = value_381
                                                            value_383 = _Cell(value_382)
                                                            _stmt_stack[-1].append(value_383)
                                                            value_384 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_372, value_374, value_376, value_383)
                                                            _stmt_stack[-1].append(value_384)
                                                            value_385 = value_384
                                            value_161()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_386():
                                                nonlocal local_t2p_l2087_7ab6240dc0_154
                                                _stmt_stack.append([])
                                                try:
                                                    value_387 = local_t2p_l2086_1afdb1e639_149.get()
                                                    _stmt_stack[-1].append(value_387)
                                                    value_388 = _Cell(value_387)
                                                    _stmt_stack[-1].append(value_388)
                                                    value_389 = local_t2p_l2087_7ab6240dc0_154
                                                    value_390 = value_389 + 1.0
                                                    value_391 = _Cell(value_390)
                                                    _stmt_stack[-1].append(value_391)
                                                    value_392 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_388, value_391)
                                                    local_t2p_l2087_7ab6240dc0_154 = value_392
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_386()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_157:
                                if value_157.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2107_a0cbf44aea_392 = _roots.bind(_Cell(value_157.value))
                                        with _roots.heap.statement_context:
                                            value_394 = None
                                            try:
                                                try:
                                                    def value_396():
                                                        nonlocal local_t2p_l2087_7ab6240dc0_154
                                                        with _roots.heap.statement_context:
                                                            value_397 = local_t2p_l2086_1afdb1e639_149.get()
                                                            _stmt_stack[-1].append(value_397)
                                                            value_398 = _Cell(value_397)
                                                            _stmt_stack[-1].append(value_398)
                                                            value_399 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_398)
                                                    value_396()
                                                except _Thrown as value_395:
                                                    if value_395.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2108_9e66f3446d_399 = _roots.bind(_Cell(value_395.value))
                                                    else:
                                                        raise
                                            except BaseException as value_395:
                                                value_394 = value_395
                                            if not isinstance(value_394, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_394):
                                                        pass
                                                except BaseException as value_395:
                                                    value_394 = value_395
                                            if value_394 is not None:
                                                raise value_394
                                        _stmt_stack.append([])
                                        try:
                                            value_401 = local_t2p_l2107_a0cbf44aea_392.get()
                                            _stmt_stack[-1].append(value_401)
                                            raise _Thrown("_exception_1aae260824799b", value_401, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_157:
                            value_156 = value_157
                        if not isinstance(value_156, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_156):
                                    _stmt_stack.append([])
                                    try:
                                        value_402 = local_t2p_l2086_1afdb1e639_149.get()
                                        _stmt_stack[-1].append(value_402)
                                        value_403 = _Cell(value_402)
                                        _stmt_stack[-1].append(value_403)
                                        value_404 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_403)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_157:
                                value_156 = value_157
                        if value_156 is not None:
                            raise value_156
            _stmt_stack.append([])
            try:
                value_405 = local_t2p_l2077_098d73c45b_16.get()
                _stmt_stack[-1].append(value_405)
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_406)
                _stmt_stack[-1].append(value_407)
                raise _Return(value_407)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_408)
                raise _Return(value_408)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_18078____108a9d31a9 = False
def fn_resource_0_mjs_t2p_call_18078____108a9d31a9(state, local_t2p_l2525_1a196fdb1e_0, local_t2p_l2526_f13d5c309f_1, local_t2p_l2527_17ad3f677e_2, local_t2p_l2528_f74761ad30_3, local_t2p_l2529_a37789ac0e_4, local_t2p_l2530_56ff12cf1a_5, local_t2p_l2531_6034daefbf_6):
    "Generated function: fn_resource_0_mjs_t2p_call_18078____108a9d31a9"
    global _linked_fn_resource_0_mjs_t2p_call_18078____108a9d31a9, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_18078____108a9d31a9:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_18078____108a9d31a9 = True
    with state._heap.frame(state, (local_t2p_l2525_1a196fdb1e_0, local_t2p_l2526_f13d5c309f_1, local_t2p_l2527_17ad3f677e_2, local_t2p_l2528_f74761ad30_3, local_t2p_l2529_a37789ac0e_4, local_t2p_l2530_56ff12cf1a_5, local_t2p_l2531_6034daefbf_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2525_1a196fdb1e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2526_f13d5c309f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2527_17ad3f677e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2531_6034daefbf_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2528_f74761ad30_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2529_a37789ac0e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_18078____300ead1e2a(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_call_18263____05eaa23dc9 = False
def fn_resource_0_mjs_t2p_call_18263____05eaa23dc9(state, local_t2p_l2632_1064e526d8_0, local_t2p_l2633_f1f79225a8_1, local_t2p_l2634_62fc095f2f_2, local_t2p_l2635_bd99457d47_3, local_t2p_l2636_043cf7a3dc_4):
    "Generated function: fn_resource_0_mjs_t2p_call_18263____05eaa23dc9"
    global _linked_fn_resource_0_mjs_t2p_call_18263____05eaa23dc9, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_18263____05eaa23dc9:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_18263____05eaa23dc9 = True
    with state._heap.frame(state, (local_t2p_l2632_1064e526d8_0, local_t2p_l2633_f1f79225a8_1, local_t2p_l2634_62fc095f2f_2, local_t2p_l2635_bd99457d47_3, local_t2p_l2636_043cf7a3dc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2632_1064e526d8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2633_f1f79225a8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2634_62fc095f2f_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2635_bd99457d47_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2636_043cf7a3dc_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2636_043cf7a3dc_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2636_043cf7a3dc_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2636_043cf7a3dc_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(3.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_method_18263____706c57daba(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_18693____1454691815 = False
def fn_resource_0_mjs_t2p_method_18693____1454691815(state, local_t2p_l2674_2ea4419074_0, local_t2p_l2675_9c086e6359_1, local_t2p_l2676_d621fb9f8b_2, local_t2p_l2677_c0b0a795d2_3, local_t2p_l2678_e604e47136_4):
    "Generated function: fn_resource_0_mjs_t2p_method_18693____1454691815"
    global _linked_fn_resource_0_mjs_t2p_method_18693____1454691815, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_method_18693____1454691815:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_method_18693____1454691815 = True
    with state._heap.frame(state, (local_t2p_l2674_2ea4419074_0, local_t2p_l2675_9c086e6359_1, local_t2p_l2676_d621fb9f8b_2, local_t2p_l2677_c0b0a795d2_3, local_t2p_l2678_e604e47136_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2677_c0b0a795d2_3.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("entryErrorListeners")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2679_6bc98fd03f_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2679_6bc98fd03f_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2679_6bc98fd03f_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "add"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2680_bff87c0e41_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2680_bff87c0e41_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2679_6bc98fd03f_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2680_bff87c0e41_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2681_1849d71306_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2681_1849d71306_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2681_1849d71306_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2679_6bc98fd03f_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2680_bff87c0e41_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2678_e604e47136_4.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l2682_caff49f910_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l2682_caff49f910_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = _Cell("")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("()=>{this.entryErrorListeners.delete(fn)}")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2674_2ea4419074_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l2677_c0b0a795d2_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l2678_e604e47136_4.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_18749____841fbc9894(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _storage._copy_1aae260824799b(value_53, True)
                        value_55 = _Cell(value_54)
                        value_56 = capture2.get()
                        value_57 = _storage._copy_1aae260824799b(value_56, True)
                        value_58 = _Cell(value_57)
                        return value_50(value_52, value_55, value_58)
                    return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_18749____841fbc9894, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_18749____841fbc9894), (state, capture0, capture1, capture2,))
                value_59 = _roots.keep(value_50(value_45, value_47, value_49))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_39, value_40, value_41, value_42, value_43, value_60)
                _stmt_stack[-1].append(value_61)
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_20157____b802e9679e = False
def fn_resource_0_mjs_t2p_call_20157____b802e9679e(state, local_t2p_l2862_12b3516db0_0, local_t2p_l2863_f6417a77c1_1, local_t2p_l2864_eb82e885b4_2, local_t2p_l2865_2f44a2d4a9_3, local_t2p_l2866_fc3f3a72d8_4, local_t2p_l2867_8f9bdcf0d5_5):
    "Generated function: fn_resource_0_mjs_t2p_call_20157____b802e9679e"
    global _linked_fn_resource_0_mjs_t2p_call_20157____b802e9679e, unit_36522bb3f655
    if not _linked_fn_resource_0_mjs_t2p_call_20157____b802e9679e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        _linked_fn_resource_0_mjs_t2p_call_20157____b802e9679e = True
    with state._heap.frame(state, (local_t2p_l2862_12b3516db0_0, local_t2p_l2863_f6417a77c1_1, local_t2p_l2864_eb82e885b4_2, local_t2p_l2865_2f44a2d4a9_3, local_t2p_l2866_fc3f3a72d8_4, local_t2p_l2867_8f9bdcf0d5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2862_12b3516db0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2863_f6417a77c1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2867_8f9bdcf0d5_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2864_eb82e885b4_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2865_2f44a2d4a9_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_20157____62fb0f24c4(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_call_25359____afa7157cd5 = False
def fn_resource_0_mjs_t2p_call_25359____afa7157cd5(state, local_t2p_l3043_9c24a53cc0_0, local_t2p_l3044_c0e9b8c411_1, local_t2p_l3045_dfdbda24a1_2, local_t2p_l3046_e810442859_3, local_t2p_l3047_403430198e_4):
    "Generated function: fn_resource_0_mjs_t2p_call_25359____afa7157cd5"
    global _linked_fn_resource_0_mjs_t2p_call_25359____afa7157cd5, unit_2a4ff9200202, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_25359____afa7157cd5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_25359____afa7157cd5 = True
    with state._heap.frame(state, (local_t2p_l3043_9c24a53cc0_0, local_t2p_l3044_c0e9b8c411_1, local_t2p_l3045_dfdbda24a1_2, local_t2p_l3046_e810442859_3, local_t2p_l3047_403430198e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3043_9c24a53cc0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3047_403430198e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3044_c0e9b8c411_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3045_dfdbda24a1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3047_403430198e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_25359____7ec5d890f7(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_25424____91e3423898 = False
def fn_resource_0_mjs_t2p_fn_25424____91e3423898(state, local_t2p_l3061_cc8022d6d4_0, local_t2p_l3062_fcd4418959_1, local_t2p_l3063_448bf3ad9f_2, local_t2p_l3064_873c5c774d_3, local_t2p_l3065_4cc9e4b2f3_4, local_t2p_l3066_e09aba16e3_5, local_t2p_l3067_6697fd0620_6, local_t2p_l3068_29f7341b4e_7, local_t2p_l3069_82e2dd8596_8):
    "Generated function: fn_resource_0_mjs_t2p_fn_25424____91e3423898"
    global _linked_fn_resource_0_mjs_t2p_fn_25424____91e3423898, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_25424____91e3423898:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_25424____91e3423898 = True
    with state._heap.frame(state, (local_t2p_l3061_cc8022d6d4_0, local_t2p_l3062_fcd4418959_1, local_t2p_l3063_448bf3ad9f_2, local_t2p_l3064_873c5c774d_3, local_t2p_l3065_4cc9e4b2f3_4, local_t2p_l3066_e09aba16e3_5, local_t2p_l3067_6697fd0620_6, local_t2p_l3068_29f7341b4e_7, local_t2p_l3069_82e2dd8596_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_10 = local_t2p_l3065_4cc9e4b2f3_4.get()
                local_t2p_l3070_3c97677913_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3070_3c97677913_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_12 = 0.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_12,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = local_t2p_l3061_cc8022d6d4_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell("useSyncExternalStoreWithSelector")
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l3062_fcd4418959_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l3063_448bf3ad9f_2.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        with _roots.heap.scope_context:
                            try:
                                value_32 = 0.0
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_32,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_34)
                            value_35 = value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l3068_29f7341b4e_7.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l3069_82e2dd8596_8.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _roots.keep(_Vector([value_27, value_31, value_36, value_38, value_40], 5))
                        local_t2p_l3071_13aeff033f_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l3071_13aeff033f_41)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_21, value_23, value_45, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_25310____2b2175bb18 = False
def fn_resource_0_mjs_t2p_fn_25310____2b2175bb18(state, local_t2p_l3079_26785843ae_0, local_t2p_l3080_6973538dc5_1, local_t2p_l3081_1a27c7a923_2, local_t2p_l3082_3eefb7a175_3, local_t2p_l3083_336ea40e31_4, local_t2p_l3084_f685f97cf2_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_25310____2b2175bb18"
    global _linked_fn_resource_0_mjs_t2p_fn_25310____2b2175bb18, unit_36522bb3f655, unit_6f581fc356f0, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_25310____2b2175bb18:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_25310____2b2175bb18 = True
    with state._heap.frame(state, (local_t2p_l3079_26785843ae_0, local_t2p_l3080_6973538dc5_1, local_t2p_l3081_1a27c7a923_2, local_t2p_l3082_3eefb7a175_3, local_t2p_l3083_336ea40e31_4, local_t2p_l3084_f685f97cf2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("subscribe")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l3085_63f9d12ae0_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3085_63f9d12ae0_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("getSnapshot")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3086_892418af40_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3086_892418af40_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3085_63f9d12ae0_9
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("subscribe")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("fn=>w.subscribe(fn)")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3084_f685f97cf2_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_resource_0_mjs_t2p_call_25359____afa7157cd5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_1aae260824799b(value_25, True)
                        value_27 = _Cell(value_26)
                        return value_24(value_27)
                    return _Function(fn_resource_0_mjs_t2p_call_25359____afa7157cd5, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_25359____afa7157cd5), (state, capture0,))
                value_28 = _roots.keep(value_24(value_23))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_17, value_18, value_19, value_20, value_21, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l3086_892418af40_13
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("getSnapshot")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("()=>w.getSnapshot()")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l3084_f685f97cf2_5.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                def value_42(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_25397____1a4c933577(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _storage._copy_1aae260824799b(value_43, True)
                        value_45 = _Cell(value_44)
                        return value_42(value_45)
                    return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_25397____1a4c933577, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_25397____1a4c933577), (state, capture0,))
                value_46 = _roots.keep(value_42(value_41))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_35, value_36, value_37, value_38, value_39, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = _Cell("useSelector")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(2.0)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("function useSelector(sel,eq){return(0,import_with_selector.useSyncExternalStoreWithSelector)(subscribe,getSnapshot,void 0,sel,eq)}")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(True)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l3079_26785843ae_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l3085_63f9d12ae0_9
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l3086_892418af40_13
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                def value_62(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_25424____826c5ccedf(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_63 = capture0.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture1.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture2.get()
                        value_68 = _Cell(value_67)
                        return value_62(value_64, value_66, value_68)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_25424____826c5ccedf, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_25424____826c5ccedf), (state, capture0, capture1, capture2,))
                value_69 = _roots.keep(value_62(value_57, value_59, value_61))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_51, value_52, value_53, value_54, value_55, value_70)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_72)
                return value_72
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_28746____afdbeb4232 = False
def fn_resource_0_mjs_t2p_call_28746____afdbeb4232(state, local_t2p_l3438_7e72767801_0, local_t2p_l3439_52c1a563ac_1, local_t2p_l3440_f3d3d34c4e_2, local_t2p_l3441_0678027da0_3, local_t2p_l3442_1323d90cc9_4, local_t2p_l3443_b18d8a1614_5, local_t2p_l3444_f1d2d15340_6):
    "Generated function: fn_resource_0_mjs_t2p_call_28746____afdbeb4232"
    global _linked_fn_resource_0_mjs_t2p_call_28746____afdbeb4232, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_28746____afdbeb4232:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_28746____afdbeb4232 = True
    with state._heap.frame(state, (local_t2p_l3438_7e72767801_0, local_t2p_l3439_52c1a563ac_1, local_t2p_l3440_f3d3d34c4e_2, local_t2p_l3441_0678027da0_3, local_t2p_l3442_1323d90cc9_4, local_t2p_l3443_b18d8a1614_5, local_t2p_l3444_f1d2d15340_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3438_7e72767801_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3439_52c1a563ac_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3440_f3d3d34c4e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3444_f1d2d15340_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3441_0678027da0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3442_1323d90cc9_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3443_b18d8a1614_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3444_f1d2d15340_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_28746____6563578999(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26)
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

_linked_fn_resource_0_mjs_t2p_call_36083____3f52fcb199 = False
def fn_resource_0_mjs_t2p_call_36083____3f52fcb199(state, local_t2p_l4081_8fae281898_0, local_t2p_l4082_a6c7bd623f_1, local_t2p_l4083_183ff34114_2, local_t2p_l4084_e120cd5edc_3, local_t2p_l4085_ac4baa924a_4):
    "Generated function: fn_resource_0_mjs_t2p_call_36083____3f52fcb199"
    global _linked_fn_resource_0_mjs_t2p_call_36083____3f52fcb199, unit_8bbb157562b1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_36083____3f52fcb199:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_36083____3f52fcb199 = True
    with state._heap.frame(state, (local_t2p_l4081_8fae281898_0, local_t2p_l4082_a6c7bd623f_1, local_t2p_l4083_183ff34114_2, local_t2p_l4084_e120cd5edc_3, local_t2p_l4085_ac4baa924a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4081_8fae281898_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4085_ac4baa924a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4082_a6c7bd623f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4083_183ff34114_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4085_ac4baa924a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_36083____2f32cddf65(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_36667____4f1bf798ff = False
def fn_resource_0_mjs_t2p_fn_36667____4f1bf798ff(state, local_t2p_l4170_065ebe3362_0, local_t2p_l4171_68c8411e73_1, local_t2p_l4172_856d0072eb_2, local_t2p_l4173_52b6423e01_3, local_t2p_l4174_f3975c7735_4, local_t2p_l4175_535f7753a5_5, local_t2p_l4176_2c010a75e2_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_36667____4f1bf798ff"
    global _linked_fn_resource_0_mjs_t2p_fn_36667____4f1bf798ff, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_36667____4f1bf798ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_36667____4f1bf798ff = True
    with state._heap.frame(state, (local_t2p_l4170_065ebe3362_0, local_t2p_l4171_68c8411e73_1, local_t2p_l4172_856d0072eb_2, local_t2p_l4173_52b6423e01_3, local_t2p_l4174_f3975c7735_4, local_t2p_l4175_535f7753a5_5, local_t2p_l4176_2c010a75e2_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("key")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l4177_5b6026507c_10 = value_10
                _roots.scopes[-1].append(local_t2p_l4177_5b6026507c_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l4177_5b6026507c_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l4171_68c8411e73_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l4178_84265dcc3b_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l4178_84265dcc3b_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l4178_84265dcc3b_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "get"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l4179_ded4bc8d5d_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l4179_ded4bc8d5d_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l4178_84265dcc3b_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l4179_ded4bc8d5d_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l4180_df8b8fd982_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l4180_df8b8fd982_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = local_t2p_l4180_df8b8fd982_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l4178_84265dcc3b_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l4179_ded4bc8d5d_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l4176_2c010a75e2_6.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("ctx")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l4181_a0673abf6f_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l4181_a0673abf6f_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_32, value_34, value_36, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l4177_5b6026507c_10
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                with _roots.heap.scope_context:
                    try:
                        value_55 = 0.0
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_55,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_54, value_59)
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_63)
                if value_64:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_65 = local_t2p_l4170_065ebe3362_0.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _Cell("nextSessionGenerationKey")
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_66, value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_151845____8f0bb978a4(state, value_69)
                                            _stmt_stack[-1].append(value_70)
                                            local_t2p_l4182_87862a8851_70 = value_70
                                            _roots.scopes[-1].append(local_t2p_l4182_87862a8851_70)
                                        with _roots.heap.statement_context:
                                            value_72 = local_t2p_l4182_87862a8851_70
                                            value_73 = _Cell(value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_153040____c77a5aa18d(state, value_73, value_74)
                                            _stmt_stack[-1].append(value_75)
                                            local_t2p_l4183_916ea17806_75 = value_75
                                            _roots.scopes[-1].append(local_t2p_l4183_916ea17806_75)
                                        with _roots.heap.statement_context:
                                            value_77 = local_t2p_l4170_065ebe3362_0.get()
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = local_t2p_l4183_916ea17806_75
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_78, value_80)
                                        value_82 = local_t2p_l4182_87862a8851_70
                                        value_83 = value_82
                                    local_t2p_l4184_63dc3320e4_83 = value_83
                                    _roots.scopes[-1].append(local_t2p_l4184_63dc3320e4_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l4177_5b6026507c_10
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l4184_63dc3320e4_83
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_86, value_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = local_t2p_l4184_63dc3320e4_83
                                value_91 = value_90
                            value_92 = _roots.keep(value_91)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_93 = local_t2p_l4171_68c8411e73_1.get()
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94)
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l4185_80fcf13c7b_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l4185_80fcf13c7b_95)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l4185_80fcf13c7b_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = "set"
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_99,))
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_98, value_101)
                                _stmt_stack[-1].append(value_102)
                                local_t2p_l4186_0db3545368_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l4186_0db3545368_102)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l4185_80fcf13c7b_95
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l4186_0db3545368_102
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_105, value_107)
                                _stmt_stack[-1].append(value_108)
                                local_t2p_l4187_3975e7154c_108 = value_108
                                _roots.scopes[-1].append(local_t2p_l4187_3975e7154c_108)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_110 = local_t2p_l4187_3975e7154c_108
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l4185_80fcf13c7b_95
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l4186_0db3545368_102
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l4176_2c010a75e2_6.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_117, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = local_t2p_l4177_5b6026507c_10
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _roots.keep(_Vector([value_120, value_124], 2))
                                    local_t2p_l4188_57a07224e6_125 = _roots.bind(_Cell(value_125))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_127 = _roots.keep(local_t2p_l4188_57a07224e6_125)
                                value_128 = value_127
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_111, value_113, value_115, value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = value_130
                    except (_Return, _Thrown) as _stmt_error:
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
                value_132 = local_t2p_l4177_5b6026507c_10
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                _stmt_stack[-1].append(value_134)
                _roots.operands[0].append(value_134)
                return value_134
            except (_Return, _Thrown) as _stmt_error:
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
                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_135)
                return value_135
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_40156____43668f1b98 = False
def fn_resource_0_mjs_t2p_call_40156____43668f1b98(state, local_t2p_l4436_45edef5c5b_0, local_t2p_l4437_65bde3bdfe_1, local_t2p_l4438_338a094948_2, local_t2p_l4439_185b0a5e71_3, local_t2p_l4440_a7a454cab8_4, local_t2p_l4441_5b963ab194_5, local_t2p_l4442_47b25af060_6, local_t2p_l4443_34c0fa8164_7, local_t2p_l4444_06de83821a_8, local_t2p_l4445_7c1a290d47_9):
    "Generated function: fn_resource_0_mjs_t2p_call_40156____43668f1b98"
    global _linked_fn_resource_0_mjs_t2p_call_40156____43668f1b98, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_40156____43668f1b98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_40156____43668f1b98 = True
    with state._heap.frame(state, (local_t2p_l4436_45edef5c5b_0, local_t2p_l4437_65bde3bdfe_1, local_t2p_l4438_338a094948_2, local_t2p_l4439_185b0a5e71_3, local_t2p_l4440_a7a454cab8_4, local_t2p_l4441_5b963ab194_5, local_t2p_l4442_47b25af060_6, local_t2p_l4443_34c0fa8164_7, local_t2p_l4444_06de83821a_8, local_t2p_l4445_7c1a290d47_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l4436_45edef5c5b_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4437_65bde3bdfe_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4438_338a094948_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4439_185b0a5e71_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4440_a7a454cab8_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4441_5b963ab194_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4445_7c1a290d47_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4442_47b25af060_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4443_34c0fa8164_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4444_06de83821a_8.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4445_7c1a290d47_9.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_40156____82eab2f646(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_35)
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

_linked_fn_resource_0_mjs_t2p_fn_41846____124420665a = False
def fn_resource_0_mjs_t2p_fn_41846____124420665a(state, local_t2p_l4454_4163a18d83_0, local_t2p_l4455_11d2897e89_1, local_t2p_l4456_1e16f34301_2, local_t2p_l4457_bb8e6c8624_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_41846____124420665a"
    global _linked_fn_resource_0_mjs_t2p_fn_41846____124420665a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_41846____124420665a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_41846____124420665a = True
    with state._heap.frame(state, (local_t2p_l4454_4163a18d83_0, local_t2p_l4455_11d2897e89_1, local_t2p_l4456_1e16f34301_2, local_t2p_l4457_bb8e6c8624_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4457_bb8e6c8624_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("scope")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = "root"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_9, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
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

_linked_fn_resource_0_mjs_t2p_call_50864____5a58b454e2 = False
def fn_resource_0_mjs_t2p_call_50864____5a58b454e2(state, local_t2p_l5209_6c0e5e99fb_0, local_t2p_l5210_6c56b39c76_1, local_t2p_l5211_d1f7bd4334_2, local_t2p_l5212_eaa8851bbc_3, local_t2p_l5213_125fa14925_4, local_t2p_l5214_d89732fee3_5, local_t2p_l5215_a204c4e095_6):
    "Generated function: fn_resource_0_mjs_t2p_call_50864____5a58b454e2"
    global _linked_fn_resource_0_mjs_t2p_call_50864____5a58b454e2, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_50864____5a58b454e2:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_50864____5a58b454e2 = True
    with state._heap.frame(state, (local_t2p_l5209_6c0e5e99fb_0, local_t2p_l5210_6c56b39c76_1, local_t2p_l5211_d1f7bd4334_2, local_t2p_l5212_eaa8851bbc_3, local_t2p_l5213_125fa14925_4, local_t2p_l5214_d89732fee3_5, local_t2p_l5215_a204c4e095_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5209_6c0e5e99fb_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5210_6c56b39c76_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5211_d1f7bd4334_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5215_a204c4e095_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5212_eaa8851bbc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5213_125fa14925_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_50864____0e1015d127(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_call_53912____f05e8e53e7 = False
def fn_resource_0_mjs_t2p_call_53912____f05e8e53e7(state, local_t2p_l5562_dc1dc8c75a_0, local_t2p_l5563_8bfd7b2961_1, local_t2p_l5564_e465025f9b_2, local_t2p_l5565_e035041482_3, local_t2p_l5566_ede7b839e1_4, local_t2p_l5567_c776d644f0_5, local_t2p_l5568_ab9beed79d_6, local_t2p_l5569_3a6cd518e0_7, local_t2p_l5570_ad957108f7_8, local_t2p_l5571_5f7cb37e49_9):
    "Generated function: fn_resource_0_mjs_t2p_call_53912____f05e8e53e7"
    global _linked_fn_resource_0_mjs_t2p_call_53912____f05e8e53e7, unit_8bbb157562b1, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_53912____f05e8e53e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_53912____f05e8e53e7 = True
    with state._heap.frame(state, (local_t2p_l5562_dc1dc8c75a_0, local_t2p_l5563_8bfd7b2961_1, local_t2p_l5564_e465025f9b_2, local_t2p_l5565_e035041482_3, local_t2p_l5566_ede7b839e1_4, local_t2p_l5567_c776d644f0_5, local_t2p_l5568_ab9beed79d_6, local_t2p_l5569_3a6cd518e0_7, local_t2p_l5570_ad957108f7_8, local_t2p_l5571_5f7cb37e49_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l5562_dc1dc8c75a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l5563_8bfd7b2961_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5564_e465025f9b_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5565_e035041482_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5566_ede7b839e1_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5567_c776d644f0_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5571_5f7cb37e49_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5568_ab9beed79d_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5569_3a6cd518e0_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5570_ad957108f7_8.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5571_5f7cb37e49_9.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_53912____6b6a87e5ac(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_35)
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

_linked_fn_resource_0_mjs_t2p_call_55039____e9feb2f9e5 = False
def fn_resource_0_mjs_t2p_call_55039____e9feb2f9e5(state, local_t2p_l5721_a47ff63655_0, local_t2p_l5722_67c79b6fcf_1, local_t2p_l5723_15b036640d_2, local_t2p_l5724_40f57f0e77_3, local_t2p_l5725_44426f688c_4, local_t2p_l5726_ca97b8c932_5, local_t2p_l5727_cc588257fc_6, local_t2p_l5728_62d787f6c5_7, local_t2p_l5729_dc0f5e1ce0_8, local_t2p_l5730_171a148829_9, local_t2p_l5731_1e5275a3ff_10, local_t2p_l5732_ecdcf36550_11, local_t2p_l5733_9beea4ab5b_12):
    "Generated function: fn_resource_0_mjs_t2p_call_55039____e9feb2f9e5"
    global _linked_fn_resource_0_mjs_t2p_call_55039____e9feb2f9e5, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_55039____e9feb2f9e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_55039____e9feb2f9e5 = True
    with state._heap.frame(state, (local_t2p_l5721_a47ff63655_0, local_t2p_l5722_67c79b6fcf_1, local_t2p_l5723_15b036640d_2, local_t2p_l5724_40f57f0e77_3, local_t2p_l5725_44426f688c_4, local_t2p_l5726_ca97b8c932_5, local_t2p_l5727_cc588257fc_6, local_t2p_l5728_62d787f6c5_7, local_t2p_l5729_dc0f5e1ce0_8, local_t2p_l5730_171a148829_9, local_t2p_l5731_1e5275a3ff_10, local_t2p_l5732_ecdcf36550_11, local_t2p_l5733_9beea4ab5b_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5721_a47ff63655_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5722_67c79b6fcf_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5723_15b036640d_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5724_40f57f0e77_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5725_44426f688c_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5726_ca97b8c932_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5727_cc588257fc_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5728_62d787f6c5_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5729_dc0f5e1ce0_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5733_9beea4ab5b_12.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5730_171a148829_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5731_1e5275a3ff_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5733_9beea4ab5b_12.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_55039____69b9e61044(state, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_42)
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_58216____de23a85c7c = False
def fn_resource_0_mjs_t2p_fn_58216____de23a85c7c(state, local_t2p_l6058_64d7e981f6_0, local_t2p_l6059_1f50684063_1, local_t2p_l6060_dd41777e4d_2, local_t2p_l6061_cac10c3834_3, local_t2p_l6062_b18adb62a1_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_58216____de23a85c7c"
    global _linked_fn_resource_0_mjs_t2p_fn_58216____de23a85c7c, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_58216____de23a85c7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_58216____de23a85c7c = True
    with state._heap.frame(state, (local_t2p_l6058_64d7e981f6_0, local_t2p_l6059_1f50684063_1, local_t2p_l6060_dd41777e4d_2, local_t2p_l6061_cac10c3834_3, local_t2p_l6062_b18adb62a1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l6059_1f50684063_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l6063_7ac0a2d96b_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l6063_7ac0a2d96b_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l6063_7ac0a2d96b_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "getVersion"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l6064_d0799c9a9d_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l6064_d0799c9a9d_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l6063_7ac0a2d96b_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l6064_d0799c9a9d_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l6065_e7dc228cf4_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l6065_e7dc228cf4_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l6065_e7dc228cf4_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l6063_7ac0a2d96b_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l6064_d0799c9a9d_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l6058_64d7e981f6_0.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l6066_f3c2e44fb9_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l6066_f3c2e44fb9_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_64141____d704ccf3f4 = False
def fn_resource_0_mjs_t2p_fn_64141____d704ccf3f4(state, local_t2p_l6703_7b0bdbe730_0, local_t2p_l6704_46f5013c8e_1, local_t2p_l6705_a9ea99bc5f_2, local_t2p_l6706_dc4cecd325_3, local_t2p_l6707_4efd147c80_4, local_t2p_l6708_e4c04f3b7d_5, local_t2p_l6709_58f17d9fb6_6, local_t2p_l6710_885dd1f18e_7, local_t2p_l6711_329027dbb9_8):
    "Generated function: fn_resource_0_mjs_t2p_fn_64141____d704ccf3f4"
    global _linked_fn_resource_0_mjs_t2p_fn_64141____d704ccf3f4, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_fn_64141____d704ccf3f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_fn_64141____d704ccf3f4 = True
    with state._heap.frame(state, (local_t2p_l6703_7b0bdbe730_0, local_t2p_l6704_46f5013c8e_1, local_t2p_l6705_a9ea99bc5f_2, local_t2p_l6706_dc4cecd325_3, local_t2p_l6707_4efd147c80_4, local_t2p_l6708_e4c04f3b7d_5, local_t2p_l6709_58f17d9fb6_6, local_t2p_l6710_885dd1f18e_7, local_t2p_l6711_329027dbb9_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l6712_9537559940_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l6712_9537559940_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l6712_9537559940_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("renderRoot")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("renderRoot")
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(2.0)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("renderRoot(host,ownerProps){return(0,react_jsx_runtime.jsx)(HostContext.Provider,{value:host,children:(0,react_jsx_runtime.jsx)(RootStandardProvider,{children:(0,react_jsx_runtime.jsx)(ScopeProvider,{scope:`session-maybe`,children:(0,react_jsx_runtime.jsx)(RootOutlet,{ownerProps})})})})}")
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(True)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l6703_7b0bdbe730_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l6704_46f5013c8e_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l6705_a9ea99bc5f_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l6706_dc4cecd325_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l6707_4efd147c80_4.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        def value_30(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5, argument6, argument7, argument8):
                                return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_64178____fa52a2d643(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                            def clone():
                                value_31 = capture0.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture1.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture2.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture3.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture4.get()
                                value_40 = _Cell(value_39)
                                return value_30(value_32, value_34, value_36, value_38, value_40)
                            return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_64178____fa52a2d643, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_64178____fa52a2d643), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_41 = _roots.keep(value_30(value_21, value_23, value_25, value_27, value_29))
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_15, value_16, value_17, value_18, value_19, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_13, value_14, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l6712_9537559940_10
                    value_47 = value_46
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_77361____894fdc669f = False
def fn_resource_0_mjs_t2p_fn_77361____894fdc669f(state, local_t2p_l6937_b4be1474aa_0, local_t2p_l6938_3da2d68dc3_1, local_t2p_l6939_926f7b1324_2, local_t2p_l6940_73a2f333eb_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_77361____894fdc669f"
    global _linked_fn_resource_0_mjs_t2p_fn_77361____894fdc669f, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_77361____894fdc669f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_77361____894fdc669f = True
    with state._heap.frame(state, (local_t2p_l6937_b4be1474aa_0, local_t2p_l6938_3da2d68dc3_1, local_t2p_l6939_926f7b1324_2, local_t2p_l6940_73a2f333eb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l6937_b4be1474aa_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l6941_0bd144af07_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l6941_0bd144af07_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l6941_0bd144af07_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "remove"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l6942_a77d90166b_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l6942_a77d90166b_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l6941_0bd144af07_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l6942_a77d90166b_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l6943_cc4eaef3e8_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l6943_cc4eaef3e8_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l6943_cc4eaef3e8_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l6941_0bd144af07_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6942_a77d90166b_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l6944_02a6daef81_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l6944_02a6daef81_28)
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

_linked_fn_resource_0_mjs_t2p_fn_77305____4942483af8 = False
def fn_resource_0_mjs_t2p_fn_77305____4942483af8(state, local_t2p_l6950_6686cd2221_0, local_t2p_l6951_8c9e690a74_1, local_t2p_l6952_cfbc250225_2, local_t2p_l6953_35481ac164_3, local_t2p_l6954_988215dbdc_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_77305____4942483af8"
    global _linked_fn_resource_0_mjs_t2p_fn_77305____4942483af8, unit_36522bb3f655, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_77305____4942483af8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_77305____4942483af8 = True
    with state._heap.frame(state, (local_t2p_l6950_6686cd2221_0, local_t2p_l6951_8c9e690a74_1, local_t2p_l6952_cfbc250225_2, local_t2p_l6953_35481ac164_3, local_t2p_l6954_988215dbdc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6951_8c9e690a74_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("isConnected")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l6950_6686cd2221_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell("body")
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l6955_33fee13fb0_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l6955_33fee13fb0_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l6955_33fee13fb0_22
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = "append"
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_25, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l6956_ea06cc128a_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l6956_ea06cc128a_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l6955_33fee13fb0_22
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l6956_ea06cc128a_29
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_32, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l6957_aa469a174d_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l6957_aa469a174d_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = local_t2p_l6957_aa469a174d_35
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l6955_33fee13fb0_22
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l6956_ea06cc128a_29
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l6951_8c9e690a74_1.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _roots.keep(_Vector([value_46], 1))
                                    local_t2p_l6958_e5c604ac04_47 = _roots.bind(_Cell(value_47))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = _roots.keep(local_t2p_l6958_e5c604ac04_47)
                                value_50 = value_49
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_38, value_40, value_42, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = value_52
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = _Cell("")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(0.0)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("()=>{layer.remove()}")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l6951_8c9e690a74_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_77361____94c804ef69(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        return value_61(value_63)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_77361____94c804ef69, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_77361____94c804ef69), (state, capture0,))
                value_64 = _roots.keep(value_61(value_60))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_54, value_55, value_56, value_57, value_58, value_65)
                _stmt_stack[-1].append(value_66)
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
            try:
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_78629____3acde2abda = False
def fn_resource_0_mjs_t2p_call_78629____3acde2abda(state, local_t2p_l7154_1ded42d1b1_0, local_t2p_l7155_01e396395e_1, local_t2p_l7156_8dd8acf1ec_2, local_t2p_l7157_6ce1a2790f_3):
    "Generated function: fn_resource_0_mjs_t2p_call_78629____3acde2abda"
    global _linked_fn_resource_0_mjs_t2p_call_78629____3acde2abda, unit_8bbb157562b1, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_78629____3acde2abda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_78629____3acde2abda = True
    with state._heap.frame(state, (local_t2p_l7154_1ded42d1b1_0, local_t2p_l7155_01e396395e_1, local_t2p_l7156_8dd8acf1ec_2, local_t2p_l7157_6ce1a2790f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7157_6ce1a2790f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7154_1ded42d1b1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7155_01e396395e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7156_8dd8acf1ec_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7157_6ce1a2790f_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_fn_78629____38f7cfca86(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_resource_0_mjs_t2p_call_23991____9aec056b32 = False
def fn_resource_0_mjs_t2p_call_23991____9aec056b32(state, local_t2p_l7733_ea7942a133_0, local_t2p_l7734_5feff3cfc7_1, local_t2p_l7735_805441fb0f_2, local_t2p_l7736_f8543ccd3b_3, local_t2p_l7737_a6d180136e_4, local_t2p_l7738_0d8bed4ccd_5, local_t2p_l7739_cdf8c1b8bf_6, local_t2p_l7740_55d08ec6a1_7, local_t2p_l7741_a932d2d956_8, local_t2p_l7742_d2b30c471c_9):
    "Generated function: fn_resource_0_mjs_t2p_call_23991____9aec056b32"
    global _linked_fn_resource_0_mjs_t2p_call_23991____9aec056b32, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_23991____9aec056b32:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_23991____9aec056b32 = True
    with state._heap.frame(state, (local_t2p_l7733_ea7942a133_0, local_t2p_l7734_5feff3cfc7_1, local_t2p_l7735_805441fb0f_2, local_t2p_l7736_f8543ccd3b_3, local_t2p_l7737_a6d180136e_4, local_t2p_l7738_0d8bed4ccd_5, local_t2p_l7739_cdf8c1b8bf_6, local_t2p_l7740_55d08ec6a1_7, local_t2p_l7741_a932d2d956_8, local_t2p_l7742_d2b30c471c_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l7733_ea7942a133_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7734_5feff3cfc7_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7735_805441fb0f_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7736_f8543ccd3b_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7737_a6d180136e_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7738_0d8bed4ccd_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l7742_d2b30c471c_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l7739_cdf8c1b8bf_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l7740_55d08ec6a1_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7741_a932d2d956_8.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_23991____0b24374125(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30)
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

_linked_fn_resource_0_mjs_t2p_call_27927____eaedb685a0 = False
def fn_resource_0_mjs_t2p_call_27927____eaedb685a0(state, local_t2p_l7882_5fa7a91723_0, local_t2p_l7883_e788830f47_1, local_t2p_l7884_5a8a1ca1cc_2, local_t2p_l7885_edfff6c19f_3):
    "Generated function: fn_resource_0_mjs_t2p_call_27927____eaedb685a0"
    global _linked_fn_resource_0_mjs_t2p_call_27927____eaedb685a0, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_27927____eaedb685a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_27927____eaedb685a0 = True
    with state._heap.frame(state, (local_t2p_l7882_5fa7a91723_0, local_t2p_l7883_e788830f47_1, local_t2p_l7884_5a8a1ca1cc_2, local_t2p_l7885_edfff6c19f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7885_edfff6c19f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7882_5fa7a91723_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7883_e788830f47_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7885_edfff6c19f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_27927____4df316801d(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_method_37474____32a1b8b076 = False
def fn_resource_0_mjs_t2p_method_37474____32a1b8b076(state, local_t2p_l8036_e52a0f1d12_0, local_t2p_l8037_a63d3145ad_1, local_t2p_l8038_4a1c1ccfd0_2, local_t2p_l8039_ddf6ce9f8b_3, local_t2p_l8040_0bc78e8a0a_4, local_t2p_l8041_b84e7f7368_5, local_t2p_l8042_b2a781f472_6, local_t2p_l8043_a267261aa7_7):
    "Generated function: fn_resource_0_mjs_t2p_method_37474____32a1b8b076"
    global _linked_fn_resource_0_mjs_t2p_method_37474____32a1b8b076, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_method_37474____32a1b8b076:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_method_37474____32a1b8b076 = True
    with state._heap.frame(state, (local_t2p_l8036_e52a0f1d12_0, local_t2p_l8037_a63d3145ad_1, local_t2p_l8038_4a1c1ccfd0_2, local_t2p_l8039_ddf6ce9f8b_3, local_t2p_l8040_0bc78e8a0a_4, local_t2p_l8041_b84e7f7368_5, local_t2p_l8042_b2a781f472_6, local_t2p_l8043_a267261aa7_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l8043_a267261aa7_7.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l8039_ddf6ce9f8b_3.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_99045____bf6da7cd20(state, value_10, value_14)
                        value_16 = value_15
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l8044_2448fe8c62_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l8044_2448fe8c62_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = local_t2p_l8044_2448fe8c62_17
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_20)
                    if value_21:
                        value_23 = local_t2p_l8044_2448fe8c62_17
                        value_22 = value_23
                    else:
                        value_24 = local_t2p_l8043_a267261aa7_7.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8040_0bc78e8a0a_4.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_99045____bf6da7cd20(state, value_25, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_22 = value_32
                    value_33 = _roots.keep(value_22)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_34)
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l8043_a267261aa7_7.get()
                        _stmt_stack[-1].append(value_36)
                        raise _Thrown("_exception_1aae260824799b", value_36, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l8045_6ddb93af8a_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l8045_6ddb93af8a_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l8045_6ddb93af8a_37
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("failed")
                        _stmt_stack[-1].append(value_41)
                        value_42 = True
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_40, value_41, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l8045_6ddb93af8a_37
                    value_47 = value_46
                raise _Return(value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_48)
                raise _Return(value_48)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_65151____4df711b59b = False
def fn_resource_0_mjs_t2p_fn_65151____4df711b59b(state, local_t2p_l8224_a4d59a729f_0, local_t2p_l8225_7da633bb74_1, local_t2p_l8226_0d2bd2c82c_2, local_t2p_l8227_fe6fb0eaec_3, local_t2p_l8228_4c9bf988ac_4, local_t2p_l8229_b4ec925d88_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_65151____4df711b59b"
    global _linked_fn_resource_0_mjs_t2p_fn_65151____4df711b59b, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_65151____4df711b59b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_65151____4df711b59b = True
    with state._heap.frame(state, (local_t2p_l8224_a4d59a729f_0, local_t2p_l8225_7da633bb74_1, local_t2p_l8226_0d2bd2c82c_2, local_t2p_l8227_fe6fb0eaec_3, local_t2p_l8228_4c9bf988ac_4, local_t2p_l8229_b4ec925d88_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l8225_7da633bb74_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_rootListeners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l8230_d895b2dd0f_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l8230_d895b2dd0f_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l8230_d895b2dd0f_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "delete"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l8231_ae37117f1c_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l8231_ae37117f1c_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l8230_d895b2dd0f_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l8231_ae37117f1c_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l8232_4097c1f7a1_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l8232_4097c1f7a1_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l8232_4097c1f7a1_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l8230_d895b2dd0f_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l8231_ae37117f1c_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l8226_0d2bd2c82c_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l8233_1e3b503cdd_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l8233_1e3b503cdd_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_65287____28e95e036a = False
def fn_resource_0_mjs_t2p_call_65287____28e95e036a(state, local_t2p_l8262_f8cf887da0_0, local_t2p_l8263_62901985b7_1, local_t2p_l8264_9c299c9478_2, local_t2p_l8265_ff5c2f438c_3, local_t2p_l8266_5d4c442cca_4, local_t2p_l8267_d9af2c76d2_5):
    "Generated function: fn_resource_0_mjs_t2p_call_65287____28e95e036a"
    global _linked_fn_resource_0_mjs_t2p_call_65287____28e95e036a, unit_2a4ff9200202
    if not _linked_fn_resource_0_mjs_t2p_call_65287____28e95e036a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        _linked_fn_resource_0_mjs_t2p_call_65287____28e95e036a = True
    with state._heap.frame(state, (local_t2p_l8262_f8cf887da0_0, local_t2p_l8263_62901985b7_1, local_t2p_l8264_9c299c9478_2, local_t2p_l8265_ff5c2f438c_3, local_t2p_l8266_5d4c442cca_4, local_t2p_l8267_d9af2c76d2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8262_f8cf887da0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l8263_62901985b7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8267_d9af2c76d2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8264_9c299c9478_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l8265_ff5c2f438c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_65287____5b1f1d903b(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_call_66981____7f69cb3118 = False
def fn_resource_0_mjs_t2p_call_66981____7f69cb3118(state, local_t2p_l8590_671a70363e_0, local_t2p_l8591_0a9367f38b_1, local_t2p_l8592_c9829fc51c_2, local_t2p_l8593_722dd50c6f_3, local_t2p_l8594_f3fa0df035_4, local_t2p_l8595_4b52bb4793_5, local_t2p_l8596_cd1d3b9712_6):
    "Generated function: fn_resource_0_mjs_t2p_call_66981____7f69cb3118"
    global _linked_fn_resource_0_mjs_t2p_call_66981____7f69cb3118, unit_4c2ce7d21b60
    if not _linked_fn_resource_0_mjs_t2p_call_66981____7f69cb3118:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        _linked_fn_resource_0_mjs_t2p_call_66981____7f69cb3118 = True
    with state._heap.frame(state, (local_t2p_l8590_671a70363e_0, local_t2p_l8591_0a9367f38b_1, local_t2p_l8592_c9829fc51c_2, local_t2p_l8593_722dd50c6f_3, local_t2p_l8594_f3fa0df035_4, local_t2p_l8595_4b52bb4793_5, local_t2p_l8596_cd1d3b9712_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8590_671a70363e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8591_0a9367f38b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8592_c9829fc51c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8596_cd1d3b9712_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8593_722dd50c6f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8594_f3fa0df035_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_66981____70886d344e(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_fn_70614____0c949a7148 = False
def fn_resource_0_mjs_t2p_fn_70614____0c949a7148(state, local_t2p_l9257_c25cbeb774_0, local_t2p_l9258_07f97926cd_1, local_t2p_l9259_cdd9668ec1_2, local_t2p_l9260_b74d482064_3, local_t2p_l9261_8dbaca5ac0_4, local_t2p_l9262_2cdfd52cb4_5, local_t2p_l9263_280e652946_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_70614____0c949a7148"
    global _linked_fn_resource_0_mjs_t2p_fn_70614____0c949a7148, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_70614____0c949a7148:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_70614____0c949a7148 = True
    with state._heap.frame(state, (local_t2p_l9257_c25cbeb774_0, local_t2p_l9258_07f97926cd_1, local_t2p_l9259_cdd9668ec1_2, local_t2p_l9260_b74d482064_3, local_t2p_l9261_8dbaca5ac0_4, local_t2p_l9262_2cdfd52cb4_5, local_t2p_l9263_280e652946_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l9258_07f97926cd_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("_core")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l9264_63a9babdc8_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l9264_63a9babdc8_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l9264_63a9babdc8_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "subscribe"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l9265_c30c44e72f_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l9265_c30c44e72f_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l9264_63a9babdc8_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l9265_c30c44e72f_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l9266_2283be2618_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l9266_2283be2618_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l9266_2283be2618_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l9264_63a9babdc8_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l9265_c30c44e72f_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l9262_2cdfd52cb4_5.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l9263_280e652946_6.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l9267_61bb901f67_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l9267_61bb901f67_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_27, value_29, value_31, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_71669____c704287bbc = False
def fn_resource_0_mjs_t2p_call_71669____c704287bbc(state, local_t2p_l9518_ae6dcf63da_0, local_t2p_l9519_419d5f513f_1, local_t2p_l9520_f3418bde9d_2, local_t2p_l9521_b39e5eb52e_3, local_t2p_l9522_8dec0ef0b2_4, local_t2p_l9523_a6556bbe1a_5):
    "Generated function: fn_resource_0_mjs_t2p_call_71669____c704287bbc"
    global _linked_fn_resource_0_mjs_t2p_call_71669____c704287bbc, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_71669____c704287bbc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_71669____c704287bbc = True
    with state._heap.frame(state, (local_t2p_l9518_ae6dcf63da_0, local_t2p_l9519_419d5f513f_1, local_t2p_l9520_f3418bde9d_2, local_t2p_l9521_b39e5eb52e_3, local_t2p_l9522_8dec0ef0b2_4, local_t2p_l9523_a6556bbe1a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9518_ae6dcf63da_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9519_419d5f513f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9523_a6556bbe1a_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9520_f3418bde9d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9521_b39e5eb52e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9523_a6556bbe1a_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_71669____c4eb2441b7(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_74510____7fcbd9f21c = False
def fn_resource_0_mjs_t2p_call_74510____7fcbd9f21c(state, local_t2p_l9801_bab695cfe5_0, local_t2p_l9802_68441c21cc_1, local_t2p_l9803_72afc0ed8f_2, local_t2p_l9804_a3a4bb61be_3, local_t2p_l9805_235935f642_4):
    "Generated function: fn_resource_0_mjs_t2p_call_74510____7fcbd9f21c"
    global _linked_fn_resource_0_mjs_t2p_call_74510____7fcbd9f21c, unit_36522bb3f655
    if not _linked_fn_resource_0_mjs_t2p_call_74510____7fcbd9f21c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        _linked_fn_resource_0_mjs_t2p_call_74510____7fcbd9f21c = True
    with state._heap.frame(state, (local_t2p_l9801_bab695cfe5_0, local_t2p_l9802_68441c21cc_1, local_t2p_l9803_72afc0ed8f_2, local_t2p_l9804_a3a4bb61be_3, local_t2p_l9805_235935f642_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l9801_bab695cfe5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9805_235935f642_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l9802_68441c21cc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9803_72afc0ed8f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_74510____eb883c5c3d(state, value_7, value_9, value_11, value_13)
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

_linked_fn_resource_0_mjs_t2p_call_76066____c06be75892 = False
def fn_resource_0_mjs_t2p_call_76066____c06be75892(state, local_t2p_l10130_7c060fd5e7_0, local_t2p_l10131_b614aa8c22_1, local_t2p_l10132_9c3f7db16d_2, local_t2p_l10133_f092da1a37_3, local_t2p_l10134_b86faf25d7_4, local_t2p_l10135_188c2666a4_5, local_t2p_l10136_b8ba632e20_6):
    "Generated function: fn_resource_0_mjs_t2p_call_76066____c06be75892"
    global _linked_fn_resource_0_mjs_t2p_call_76066____c06be75892, unit_0f7ae018257e
    if not _linked_fn_resource_0_mjs_t2p_call_76066____c06be75892:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        _linked_fn_resource_0_mjs_t2p_call_76066____c06be75892 = True
    with state._heap.frame(state, (local_t2p_l10130_7c060fd5e7_0, local_t2p_l10131_b614aa8c22_1, local_t2p_l10132_9c3f7db16d_2, local_t2p_l10133_f092da1a37_3, local_t2p_l10134_b86faf25d7_4, local_t2p_l10135_188c2666a4_5, local_t2p_l10136_b8ba632e20_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10130_7c060fd5e7_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10131_b614aa8c22_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10132_9c3f7db16d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10136_b8ba632e20_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10133_f092da1a37_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10134_b86faf25d7_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_76066____8f045ff9e3(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_call_75971____61f9d0f266 = False
def fn_resource_0_mjs_t2p_call_75971____61f9d0f266(state, local_t2p_l10149_dced62cbf1_0, local_t2p_l10150_8ca4514bd6_1, local_t2p_l10151_1dade8e324_2, local_t2p_l10152_7957288295_3):
    "Generated function: fn_resource_0_mjs_t2p_call_75971____61f9d0f266"
    global _linked_fn_resource_0_mjs_t2p_call_75971____61f9d0f266, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_75971____61f9d0f266:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_75971____61f9d0f266 = True
    with state._heap.frame(state, (local_t2p_l10149_dced62cbf1_0, local_t2p_l10150_8ca4514bd6_1, local_t2p_l10151_1dade8e324_2, local_t2p_l10152_7957288295_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10152_7957288295_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10149_dced62cbf1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10150_8ca4514bd6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10151_1dade8e324_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l10152_7957288295_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10152_7957288295_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_75971____377ddfd605(state, value_6, value_8, value_10, value_12, value_17, value_22)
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

def fn_resource_0_mjs_t2p_fn_77581____9d86b1155d(state, local_t2p_l10153_58b790da22_0, local_t2p_l10154_f8d022f8d6_1, local_t2p_l10155_fbc329bd45_2, local_t2p_l10156_3cbe20525d_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_77581____9d86b1155d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l10156_3cbe20525d_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l10153_58b790da22_0, local_t2p_l10154_f8d022f8d6_1, local_t2p_l10155_fbc329bd45_2, local_t2p_l10156_3cbe20525d_3, _leaf_result))

_linked_fn_resource_0_mjs_t2p_method_80648____d44c170eb8 = False
def fn_resource_0_mjs_t2p_method_80648____d44c170eb8(state, local_t2p_l10272_200e8e5542_0, local_t2p_l10273_f52e6ea105_1, local_t2p_l10274_f12d0fb8ed_2, local_t2p_l10275_6d4dbfd0ac_3, local_t2p_l10276_6843cbd0e0_4):
    "Generated function: fn_resource_0_mjs_t2p_method_80648____d44c170eb8"
    global _linked_fn_resource_0_mjs_t2p_method_80648____d44c170eb8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_80648____d44c170eb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_80648____d44c170eb8 = True
    with state._heap.frame(state, (local_t2p_l10272_200e8e5542_0, local_t2p_l10273_f52e6ea105_1, local_t2p_l10274_f12d0fb8ed_2, local_t2p_l10275_6d4dbfd0ac_3, local_t2p_l10276_6843cbd0e0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l10276_6843cbd0e0_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("disposed")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_12)
                        raise _Return(value_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_13 = local_t2p_l10276_6843cbd0e0_4.get()
                        local_t2p_l10277_39f2deb561_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l10277_39f2deb561_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_15 = "disposed"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                        local_t2p_l10278_3bda31d8d8_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l10278_3bda31d8d8_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_18 = True
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_18,))
                            local_t2p_l10279_d9484b39e6_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l10279_d9484b39e6_19)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l10277_39f2deb561_13
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l10278_3bda31d8d8_16
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l10279_d9484b39e6_19
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_22, value_24, value_26, value_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = local_t2p_l10279_d9484b39e6_19
                        value_30 = value_29
                    value_31 = _roots.keep(value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_34 = local_t2p_l10276_6843cbd0e0_4.get()
                                    local_t2p_l10280_8e61c4e315_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l10280_8e61c4e315_34)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l10280_8e61c4e315_34
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = "unsubscribe"
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_38,))
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_37, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    local_t2p_l10281_9cebd4b151_41 = value_41
                                    _roots.scopes[-1].append(local_t2p_l10281_9cebd4b151_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l10280_8e61c4e315_34
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l10281_9cebd4b151_41
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_44, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    local_t2p_l10282_87dc824b34_47 = value_47
                                    _roots.scopes[-1].append(local_t2p_l10282_87dc824b34_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = local_t2p_l10282_87dc824b34_47
                                value_50 = value_49.tag
                                value_51 = value_50 == 0
                                value_52 = value_51
                                if not value_51:
                                    value_53 = local_t2p_l10282_87dc824b34_47
                                    value_54 = value_53.tag
                                    value_55 = value_54 == 1
                                    value_52 = value_55
                                if value_52:
                                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_57)
                                    value_56 = value_57
                                else:
                                    value_58 = local_t2p_l10282_87dc824b34_47
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l10280_8e61c4e315_34
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l10281_9cebd4b151_41
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_64 = _Vector([], 0)
                                            local_t2p_l10283_dba020ff73_64 = _roots.bind(_Cell(value_64))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_66 = _roots.keep(local_t2p_l10283_dba020ff73_64)
                                        value_67 = value_66
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_59, value_61, value_63, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_56 = value_69
                                value_70 = _roots.keep(value_56)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_33:
                        raise
                except BaseException as value_33:
                    value_32 = value_33
                if not isinstance(value_32, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_32):
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_71():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_72 = local_t2p_l10276_6843cbd0e0_4.get()
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell("records")
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_73, value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    local_t2p_l10284_2869f1db73_75 = value_75
                                                    _roots.scopes[-1].append(local_t2p_l10284_2869f1db73_75)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_77 = local_t2p_l10284_2869f1db73_75
                                                    value_78 = _Cell(value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = "values"
                                                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_79,))
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_78, value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    local_t2p_l10285_11075989e7_82 = value_82
                                                    _roots.scopes[-1].append(local_t2p_l10285_11075989e7_82)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_84 = local_t2p_l10284_2869f1db73_75
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = local_t2p_l10285_11075989e7_82
                                                    value_87 = _Cell(value_86)
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_85, value_87)
                                                    _stmt_stack[-1].append(value_88)
                                                    local_t2p_l10286_35dc6e48ed_88 = value_88
                                                    _roots.scopes[-1].append(local_t2p_l10286_35dc6e48ed_88)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_90 = local_t2p_l10286_35dc6e48ed_88
                                                value_91 = _Cell(value_90)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = local_t2p_l10284_2869f1db73_75
                                                value_93 = _Cell(value_92)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = local_t2p_l10285_11075989e7_82
                                                value_95 = _Cell(value_94)
                                                _stmt_stack[-1].append(value_95)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_96 = _Vector([], 0)
                                                        local_t2p_l10287_38caeff0c5_96 = _roots.bind(_Cell(value_96))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_98 = _roots.keep(local_t2p_l10287_38caeff0c5_96)
                                                    value_99 = value_98
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_91, value_93, value_95, value_100)
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = value_101
                                            return value_102
                                        value_103 = _roots.keep(value_71())
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_104)
                                        _stmt_stack[-1].append(value_105)
                                        local_t2p_l10288_c683d17f3e_105 = _roots.bind(_Cell(value_105))
                                    _stmt_stack.append([])
                                    try:
                                        value_107 = local_t2p_l10288_c683d17f3e_105.get()
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_108, value_109)
                                        local_t2p_l10289_88ad8c99d7_110 = value_110
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_112 = None
                                        try:
                                            try:
                                                def value_114():
                                                    nonlocal local_t2p_l10289_88ad8c99d7_110
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_115 = local_t2p_l10289_88ad8c99d7_110
                                                                value_116 = value_115 >= 0.0
                                                                value_117 = value_116
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_117:
                                                                break
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_118 = local_t2p_l10288_c683d17f3e_105.get()
                                                                        _stmt_stack[-1].append(value_118)
                                                                        value_119 = _Cell(value_118)
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = local_t2p_l10289_88ad8c99d7_110
                                                                        value_121 = _Cell(value_120)
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_119, value_121)
                                                                        _stmt_stack[-1].append(value_122)
                                                                        local_t2p_l10290_d6819144bf_122 = value_122
                                                                        _roots.scopes[-1].append(local_t2p_l10290_d6819144bf_122)
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_124 = local_t2p_l10290_d6819144bf_122
                                                                                value_125 = _Cell(value_124)
                                                                                _stmt_stack[-1].append(value_125)
                                                                                value_126 = _Cell("element")
                                                                                _stmt_stack[-1].append(value_126)
                                                                                value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_125, value_126)
                                                                                _stmt_stack[-1].append(value_127)
                                                                                local_t2p_l10291_426511cc06_127 = value_127
                                                                                _roots.scopes[-1].append(local_t2p_l10291_426511cc06_127)
                                                                            with _roots.heap.statement_context:
                                                                                value_129 = local_t2p_l10291_426511cc06_127
                                                                                value_130 = _Cell(value_129)
                                                                                _stmt_stack[-1].append(value_130)
                                                                                value_131 = "remove"
                                                                                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_131,))
                                                                                _stmt_stack[-1].append(value_132)
                                                                                value_133 = _Cell(value_132)
                                                                                _stmt_stack[-1].append(value_133)
                                                                                value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_130, value_133)
                                                                                _stmt_stack[-1].append(value_134)
                                                                                local_t2p_l10292_1cd8e53b54_134 = value_134
                                                                                _roots.scopes[-1].append(local_t2p_l10292_1cd8e53b54_134)
                                                                            with _roots.heap.statement_context:
                                                                                value_136 = local_t2p_l10291_426511cc06_127
                                                                                value_137 = _Cell(value_136)
                                                                                _stmt_stack[-1].append(value_137)
                                                                                value_138 = local_t2p_l10292_1cd8e53b54_134
                                                                                value_139 = _Cell(value_138)
                                                                                _stmt_stack[-1].append(value_139)
                                                                                value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_137, value_139)
                                                                                _stmt_stack[-1].append(value_140)
                                                                                local_t2p_l10293_5bd766310c_140 = value_140
                                                                                _roots.scopes[-1].append(local_t2p_l10293_5bd766310c_140)
                                                                            value_142 = local_t2p_l10293_5bd766310c_140
                                                                            value_143 = _Cell(value_142)
                                                                            _stmt_stack[-1].append(value_143)
                                                                            value_144 = local_t2p_l10291_426511cc06_127
                                                                            value_145 = _Cell(value_144)
                                                                            _stmt_stack[-1].append(value_145)
                                                                            value_146 = local_t2p_l10292_1cd8e53b54_134
                                                                            value_147 = _Cell(value_146)
                                                                            _stmt_stack[-1].append(value_147)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_148 = _Vector([], 0)
                                                                                    local_t2p_l10294_108fdf5491_148 = _roots.bind(_Cell(value_148))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_150 = _roots.keep(local_t2p_l10294_108fdf5491_148)
                                                                                value_151 = value_150
                                                                            value_152 = _Cell(value_151)
                                                                            _stmt_stack[-1].append(value_152)
                                                                            value_153 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_143, value_145, value_147, value_152)
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = value_153
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_155 = local_t2p_l10288_c683d17f3e_105.get()
                                                                    _stmt_stack[-1].append(value_155)
                                                                    value_156 = _Cell(value_155)
                                                                    _stmt_stack[-1].append(value_156)
                                                                    value_157 = local_t2p_l10289_88ad8c99d7_110
                                                                    value_158 = value_157 + 1.0
                                                                    value_159 = _Cell(value_158)
                                                                    _stmt_stack[-1].append(value_159)
                                                                    value_160 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_156, value_159)
                                                                    local_t2p_l10289_88ad8c99d7_110 = value_160
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_114()
                                            except _Thrown as value_113:
                                                if value_113.type_key == "_exception_1aae260824799b":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l10295_40428a0502_160 = _roots.bind(_Cell(value_113.value))
                                                        with _roots.heap.statement_context:
                                                            value_162 = None
                                                            try:
                                                                try:
                                                                    def value_164():
                                                                        nonlocal local_t2p_l10289_88ad8c99d7_110
                                                                        with _roots.heap.statement_context:
                                                                            value_165 = local_t2p_l10288_c683d17f3e_105.get()
                                                                            _stmt_stack[-1].append(value_165)
                                                                            value_166 = _Cell(value_165)
                                                                            _stmt_stack[-1].append(value_166)
                                                                            value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_166)
                                                                    value_164()
                                                                except _Thrown as value_163:
                                                                    if value_163.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l10296_2c309400d0_167 = _roots.bind(_Cell(value_163.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_163:
                                                                value_162 = value_163
                                                            if not isinstance(value_162, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_162):
                                                                        pass
                                                                except BaseException as value_163:
                                                                    value_162 = value_163
                                                            if value_162 is not None:
                                                                raise value_162
                                                        with _roots.heap.statement_context:
                                                            value_169 = local_t2p_l10295_40428a0502_160.get()
                                                            _stmt_stack[-1].append(value_169)
                                                            raise _Thrown("_exception_1aae260824799b", value_169, True)
                                                else:
                                                    raise
                                        except BaseException as value_113:
                                            value_112 = value_113
                                        if not isinstance(value_112, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_112):
                                                    def value_170():
                                                        nonlocal local_t2p_l10289_88ad8c99d7_110
                                                        with _roots.heap.statement_context:
                                                            value_171 = local_t2p_l10288_c683d17f3e_105.get()
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = _Cell(value_171)
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_172)
                                                    value_170()
                                            except BaseException as value_113:
                                                value_112 = value_113
                                        if value_112 is not None:
                                            raise value_112
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_174 = local_t2p_l10276_6843cbd0e0_4.get()
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = _Cell(value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell("records")
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_175, value_176)
                                        _stmt_stack[-1].append(value_177)
                                        local_t2p_l10297_4d9e08b6ec_177 = value_177
                                        _roots.scopes[-1].append(local_t2p_l10297_4d9e08b6ec_177)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_179 = local_t2p_l10297_4d9e08b6ec_177
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = "clear"
                                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_181,))
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = _Cell(value_182)
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_180, value_183)
                                        _stmt_stack[-1].append(value_184)
                                        local_t2p_l10298_3dd625a881_184 = value_184
                                        _roots.scopes[-1].append(local_t2p_l10298_3dd625a881_184)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_186 = local_t2p_l10297_4d9e08b6ec_177
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = local_t2p_l10298_3dd625a881_184
                                        value_189 = _Cell(value_188)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_187, value_189)
                                        _stmt_stack[-1].append(value_190)
                                        local_t2p_l10299_c0b636c9a0_190 = value_190
                                        _roots.scopes[-1].append(local_t2p_l10299_c0b636c9a0_190)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_192 = local_t2p_l10299_c0b636c9a0_190
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = local_t2p_l10297_4d9e08b6ec_177
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = local_t2p_l10298_3dd625a881_184
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_198 = _Vector([], 0)
                                            local_t2p_l10300_102c7fb772_198 = _roots.bind(_Cell(value_198))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_200 = _roots.keep(local_t2p_l10300_102c7fb772_198)
                                        value_201 = value_200
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_193, value_195, value_197, value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = value_203
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_33:
                        value_32 = value_33
                if value_32 is not None:
                    raise value_32
            _stmt_stack.append([])
            try:
                value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_205)
                raise _Return(value_205)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_class_expression_8012_5a44bfdc9c = False
def fn_resource_0_mjs_t2p_class_expression_8012_5a44bfdc9c(state, local_t2p_l10855_75fdf405c5_0, local_t2p_l10856_2764cffd8f_1, local_t2p_l10857_dd4bfd9edc_2):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_8012_5a44bfdc9c"
    global _linked_fn_resource_0_mjs_t2p_class_expression_8012_5a44bfdc9c, unit_0f7ae018257e, unit_232313f05355, unit_2a4ff9200202, unit_3d0c4d3b503e, unit_48257737a064, unit_a75de213592d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_8012_5a44bfdc9c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_8012_5a44bfdc9c = True
    with state._heap.frame(state, (local_t2p_l10855_75fdf405c5_0, local_t2p_l10856_2764cffd8f_1, local_t2p_l10857_dd4bfd9edc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("DocumentStyles")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(False)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l10858_d932aa0a48_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l10858_d932aa0a48_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l10859_2cdd1df9d4_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l10859_2cdd1df9d4_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("DocumentStyles")
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l10858_d932aa0a48_6
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l10855_75fdf405c5_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l10856_2764cffd8f_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l10857_dd4bfd9edc_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        def value_19(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_construct_80122____271e856966(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_20 = capture0.get()
                                value_21 = _Cell(value_20)
                                value_22 = capture1.get()
                                value_23 = _Cell(value_22)
                                value_24 = capture2.get()
                                value_25 = _Cell(value_24)
                                value_26 = capture3.get()
                                value_27 = _Cell(value_26)
                                return value_19(value_21, value_23, value_25, value_27)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_construct_80122____271e856966, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_construct_80122____271e856966), (state, capture0, capture1, capture2, capture3,))
                        value_28 = _roots.keep(value_19(value_12, value_14, value_16, value_18))
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l10859_2cdd1df9d4_8
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceClassNew_84369____8865bd7be9(state, value_10, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l10860_ee5f44f2be_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l10860_ee5f44f2be_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l10860_ee5f44f2be_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("prototype")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l10861_f54f13c16c_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l10861_f54f13c16c_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l10861_f54f13c16c_37
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("mount")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell("mount")
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(0.0)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l10858_d932aa0a48_6
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l10855_75fdf405c5_0.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l10856_2764cffd8f_1.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l10857_dd4bfd9edc_2.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        def value_52(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_80319____342f0639b3(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_53 = capture0.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture1.get()
                                value_56 = _Cell(value_55)
                                value_57 = capture2.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture3.get()
                                value_60 = _Cell(value_59)
                                return value_52(value_54, value_56, value_58, value_60)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_80319____342f0639b3, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_80319____342f0639b3), (state, capture0, capture1, capture2, capture3,))
                        value_61 = _roots.keep(value_52(value_45, value_47, value_49, value_51))
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_42, value_43, value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_40, value_41, value_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l10861_f54f13c16c_37
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("dispose")
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell("dispose")
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(0.0)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l10858_d932aa0a48_6
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l10855_75fdf405c5_0.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l10856_2764cffd8f_1.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l10857_dd4bfd9edc_2.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        def value_79(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_a75de213592d.fn_resource_0_mjs_t2p_call_80648____ac36ead1a6(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_80 = capture0.get()
                                value_81 = _Cell(value_80)
                                value_82 = capture1.get()
                                value_83 = _Cell(value_82)
                                value_84 = capture2.get()
                                value_85 = _Cell(value_84)
                                value_86 = capture3.get()
                                value_87 = _Cell(value_86)
                                return value_79(value_81, value_83, value_85, value_87)
                            return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_80648____ac36ead1a6, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_80648____ac36ead1a6), (state, capture0, capture1, capture2, capture3,))
                        value_88 = _roots.keep(value_79(value_72, value_74, value_76, value_78))
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_69, value_70, value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_67, value_68, value_91)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l10861_f54f13c16c_37
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("stylesOf")
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("stylesOf")
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(1.0)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l10858_d932aa0a48_6
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l10855_75fdf405c5_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l10856_2764cffd8f_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l10857_dd4bfd9edc_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        def value_106(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_call_80822____8752453c59(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_107 = capture0.get()
                                value_108 = _Cell(value_107)
                                value_109 = capture1.get()
                                value_110 = _Cell(value_109)
                                value_111 = capture2.get()
                                value_112 = _Cell(value_111)
                                value_113 = capture3.get()
                                value_114 = _Cell(value_113)
                                return value_106(value_108, value_110, value_112, value_114)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_80822____8752453c59, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_80822____8752453c59), (state, capture0, capture1, capture2, capture3,))
                        value_115 = _roots.keep(value_106(value_99, value_101, value_103, value_105))
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_96, value_97, value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_94, value_95, value_118)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l10861_f54f13c16c_37
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("collectStyles")
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell("collectStyles")
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(0.0)
                        _stmt_stack[-1].append(value_124)
                        value_125 = local_t2p_l10858_d932aa0a48_6
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = local_t2p_l10855_75fdf405c5_0.get()
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l10856_2764cffd8f_1.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l10857_dd4bfd9edc_2.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        def value_133(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_81613____3582e01403(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_134 = capture0.get()
                                value_135 = _Cell(value_134)
                                value_136 = capture1.get()
                                value_137 = _Cell(value_136)
                                value_138 = capture2.get()
                                value_139 = _Cell(value_138)
                                value_140 = capture3.get()
                                value_141 = _Cell(value_140)
                                return value_133(value_135, value_137, value_139, value_141)
                            return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_81613____3582e01403, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_81613____3582e01403), (state, capture0, capture1, capture2, capture3,))
                        value_142 = _roots.keep(value_133(value_126, value_128, value_130, value_132))
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_123, value_124, value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_121, value_122, value_145)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_147 = local_t2p_l10861_f54f13c16c_37
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("refresh")
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("refresh")
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(0.0)
                        _stmt_stack[-1].append(value_151)
                        value_152 = local_t2p_l10858_d932aa0a48_6
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l10855_75fdf405c5_0.get()
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l10856_2764cffd8f_1.get()
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l10857_dd4bfd9edc_2.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        def value_160(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_83257____030d785595(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_161 = capture0.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture1.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture2.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture3.get()
                                value_168 = _Cell(value_167)
                                return value_160(value_162, value_164, value_166, value_168)
                            return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_83257____030d785595, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_83257____030d785595), (state, capture0, capture1, capture2, capture3,))
                        value_169 = _roots.keep(value_160(value_153, value_155, value_157, value_159))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_150, value_151, value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_148, value_149, value_172)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l10858_d932aa0a48_6
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = local_t2p_l10860_ee5f44f2be_32
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_175, value_177)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_179 = local_t2p_l10860_ee5f44f2be_32
                    value_180 = value_179
                _roots.operands[0].append(value_180)
                return value_180
            except (_Return, _Thrown) as _stmt_error:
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
