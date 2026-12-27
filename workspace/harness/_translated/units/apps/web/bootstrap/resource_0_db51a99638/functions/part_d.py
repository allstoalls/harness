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
def fn_resource_0_mjs_t2p_class_expression_573__5b333cdb3a(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1):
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
    with state._heap.frame(state, (local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1,)) as _roots:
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
                        local_t2p_l254_9eb1c5a67d_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l252_8ef0626be3_0.get()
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
                        local_t2p_l255_f3b5395029_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l255_f3b5395029_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                        value_15 = local_t2p_l254_9eb1c5a67d_5
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l252_8ef0626be3_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l253_976a7ba71d_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l255_f3b5395029_12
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
                        value_35 = local_t2p_l255_f3b5395029_12
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_14, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l256_f6bd75e590_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l256_f6bd75e590_37
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("prototype")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_40, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l257_5f50f1db47_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l257_5f50f1db47_42
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("register")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("register")
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(2.0)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l254_9eb1c5a67d_5
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l252_8ef0626be3_0.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l253_976a7ba71d_1.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l255_f3b5395029_12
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
                        value_72 = local_t2p_l257_5f50f1db47_42
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("create")
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("create")
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(2.0)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l254_9eb1c5a67d_5
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l252_8ef0626be3_0.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l253_976a7ba71d_1.get()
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
                        value_95 = local_t2p_l254_9eb1c5a67d_5
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l256_f6bd75e590_37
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
                    value_100 = local_t2p_l256_f6bd75e590_37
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
def fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667(state, local_t2p_l333_c4a0bbdee7_0, local_t2p_l334_b526001ead_1, local_t2p_l335_a902c26e78_2, local_t2p_l336_38fbb941ca_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_5497_6055_6133__5b8be9c667 = True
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
                value_7 = local_t2p_l336_38fbb941ca_3.get()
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
def fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4(state, local_t2p_l702_aeca9e656a_0, local_t2p_l703_80f3c30de0_1, local_t2p_l704_98633b8250_2, local_t2p_l705_e7f5534963_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4, unit_4c2ce7d21b60, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2447_2922__4cec30fef4 = True
    with state._heap.frame(state, (local_t2p_l702_aeca9e656a_0, local_t2p_l703_80f3c30de0_1, local_t2p_l704_98633b8250_2, local_t2p_l705_e7f5534963_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l705_e7f5534963_3.get()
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
                value_11 = local_t2p_l705_e7f5534963_3.get()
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
                value_17 = local_t2p_l705_e7f5534963_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l702_aeca9e656a_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l703_80f3c30de0_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l704_98633b8250_2.get()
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
def fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed(state, local_t2p_l796_5bc983b448_0, local_t2p_l797_4bfa0013d6_1, local_t2p_l798_4cfe301086_2, local_t2p_l799_63244c57b8_3, local_t2p_l800_01416cdfca_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed"
    global _linked_fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed = True
    with state._heap.frame(state, (local_t2p_l796_5bc983b448_0, local_t2p_l797_4bfa0013d6_1, local_t2p_l798_4cfe301086_2, local_t2p_l799_63244c57b8_3, local_t2p_l800_01416cdfca_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l797_4bfa0013d6_1.get()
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
                        local_t2p_l801_04995216b3_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l801_04995216b3_12)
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
def fn_resource_0_mjs_t2p_call_4346____5577fb5796(state, local_t2p_l1040_4a3a623d6b_0, local_t2p_l1041_ac7d1b4b58_1, local_t2p_l1042_a61ab5391d_2, local_t2p_l1043_5ebca06a31_3, local_t2p_l1044_8a09be45bd_4):
    "Generated function: fn_resource_0_mjs_t2p_call_4346____5577fb5796"
    global _linked_fn_resource_0_mjs_t2p_call_4346____5577fb5796, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_4346____5577fb5796:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_4346____5577fb5796 = True
    with state._heap.frame(state, (local_t2p_l1040_4a3a623d6b_0, local_t2p_l1041_ac7d1b4b58_1, local_t2p_l1042_a61ab5391d_2, local_t2p_l1043_5ebca06a31_3, local_t2p_l1044_8a09be45bd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1040_4a3a623d6b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1041_ac7d1b4b58_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1042_a61ab5391d_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1043_5ebca06a31_3.get()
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

_linked_fn_resource_0_mjs_t2p_fn_9549____4c30f63632 = False
def fn_resource_0_mjs_t2p_fn_9549____4c30f63632(state, local_t2p_l1297_92a6578337_0, local_t2p_l1298_908198bfe8_1, local_t2p_l1299_edf5fcfe9a_2, local_t2p_l1300_e1827f414e_3, local_t2p_l1301_92099740ff_4, local_t2p_l1302_fa0bc6be84_5, local_t2p_l1303_885e366366_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_9549____4c30f63632"
    global _linked_fn_resource_0_mjs_t2p_fn_9549____4c30f63632, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_9549____4c30f63632:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_9549____4c30f63632 = True
    with state._heap.frame(state, (local_t2p_l1297_92a6578337_0, local_t2p_l1298_908198bfe8_1, local_t2p_l1299_edf5fcfe9a_2, local_t2p_l1300_e1827f414e_3, local_t2p_l1301_92099740ff_4, local_t2p_l1302_fa0bc6be84_5, local_t2p_l1303_885e366366_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1299_edf5fcfe9a_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("definition")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1300_e1827f414e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_14, value_18)
                value_20 = not (value_19)
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_23)
                if value_24:
                    try:
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_25)
                        return value_25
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
                        value_26 = local_t2p_l1299_edf5fcfe9a_2.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1304_72c49bd72d_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1304_72c49bd72d_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = "definition"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_30,))
                        local_t2p_l1305_e2e8581b30_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l1305_e2e8581b30_31)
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
                                    value_33 = 0.0
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_33,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_35)
                                value_36 = value_35
                            local_t2p_l1306_3a991e7162_36 = value_36
                            _roots.scopes[-1].append(local_t2p_l1306_3a991e7162_36)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l1304_72c49bd72d_28
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l1305_e2e8581b30_31
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l1306_3a991e7162_36
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(True)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_39, value_41, value_43, value_44)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = local_t2p_l1306_3a991e7162_36
                        value_47 = value_46
                    value_48 = _roots.keep(value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_49 = local_t2p_l1298_908198bfe8_1.get()
                        local_t2p_l1307_19d812566a_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l1307_19d812566a_49)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l1307_19d812566a_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "markFactoryDirty"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l1308_189a6aafe6_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l1308_189a6aafe6_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l1307_19d812566a_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l1308_189a6aafe6_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l1309_270e541cf8_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l1309_270e541cf8_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l1309_270e541cf8_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l1307_19d812566a_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l1308_189a6aafe6_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_70 = local_t2p_l1299_edf5fcfe9a_2.get()
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _roots.keep(_Vector([value_73], 1))
                            local_t2p_l1310_3613d8cd44_74 = _roots.bind(_Cell(value_74))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_76 = _roots.keep(local_t2p_l1310_3613d8cd44_74)
                        value_77 = value_76
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_65, value_67, value_69, value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = value_79
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_81 = local_t2p_l1300_e1827f414e_3.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell("store")
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_84, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        with _roots.heap.scope_context:
                            try:
                                value_88 = 0.0
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_88,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_90)
                            value_91 = value_90
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_87, value_92)
                        value_94 = not (value_93)
                        value_95 = value_94
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_95,))
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l1311_97e8d11cca_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l1311_97e8d11cca_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = local_t2p_l1311_97e8d11cca_96
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_99)
                    if value_100:
                        value_102 = local_t2p_l1300_e1827f414e_3.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("store")
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_105, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_108)
                        value_110 = value_109
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_110,))
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = "function"
                        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_113,))
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_112, value_115)
                        value_117 = not (value_116)
                        value_118 = value_117
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_118,))
                        _stmt_stack[-1].append(value_119)
                        value_101 = value_119
                    else:
                        value_120 = local_t2p_l1311_97e8d11cca_96
                        value_101 = value_120
                    value_121 = _roots.keep(value_101)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_122)
                if value_123:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_124 = _Cell("pinned")
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(False)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_124, value_125)
                            _stmt_stack[-1].append(value_126)
                            local_t2p_l1312_27ee713011_126 = value_126
                            _roots.scopes[-1].append(local_t2p_l1312_27ee713011_126)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_128 = local_t2p_l1312_27ee713011_126
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_130 = local_t2p_l1298_908198bfe8_1.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("handleScopes")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_131, value_132)
                                    _stmt_stack[-1].append(value_133)
                                    local_t2p_l1313_2e9ecc8816_133 = value_133
                                    _roots.scopes[-1].append(local_t2p_l1313_2e9ecc8816_133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_135 = local_t2p_l1313_2e9ecc8816_133
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = "get"
                                    value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_137,))
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_136, value_139)
                                    _stmt_stack[-1].append(value_140)
                                    local_t2p_l1314_037bf3f312_140 = value_140
                                    _roots.scopes[-1].append(local_t2p_l1314_037bf3f312_140)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_142 = local_t2p_l1313_2e9ecc8816_133
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = local_t2p_l1314_037bf3f312_140
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_143, value_145)
                                    _stmt_stack[-1].append(value_146)
                                    local_t2p_l1315_6d85839cc5_146 = value_146
                                    _roots.scopes[-1].append(local_t2p_l1315_6d85839cc5_146)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_148 = local_t2p_l1315_6d85839cc5_146
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = local_t2p_l1313_2e9ecc8816_133
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = local_t2p_l1314_037bf3f312_140
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_154 = local_t2p_l1300_e1827f414e_3.get()
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = _Cell("store")
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_157, value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _roots.keep(_Vector([value_160], 1))
                                        local_t2p_l1316_94b83c0777_161 = _roots.bind(_Cell(value_161))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_163 = _roots.keep(local_t2p_l1316_94b83c0777_161)
                                    value_164 = value_163
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_149, value_151, value_153, value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = value_166
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_168)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_170 = local_t2p_l1312_27ee713011_126
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_174 = 0.0
                                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_174,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = value_176
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_173, value_178)
                                    value_180 = not (value_179)
                                    value_181 = value_180
                                    value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_181,))
                                    _stmt_stack[-1].append(value_182)
                                    local_t2p_l1317_65ba9e4b78_182 = value_182
                                    _roots.scopes[-1].append(local_t2p_l1317_65ba9e4b78_182)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_184 = local_t2p_l1317_65ba9e4b78_182
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_185)
                                if value_186:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_188 = local_t2p_l1312_27ee713011_126
                                            value_189 = _Cell(value_188)
                                            _stmt_stack[-1].append(value_189)
                                            value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                            _stmt_stack[-1].append(value_190)
                                            local_t2p_l1318_7602cd944c_190 = value_190
                                            _roots.scopes[-1].append(local_t2p_l1318_7602cd944c_190)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_192 = "count"
                                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_192,))
                                            local_t2p_l1319_8e6c12d567_193 = value_193
                                            _roots.scopes[-1].append(local_t2p_l1319_8e6c12d567_193)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_195 = local_t2p_l1318_7602cd944c_190
                                            value_196 = _Cell(value_195)
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = local_t2p_l1319_8e6c12d567_193
                                            value_198 = _Cell(value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_196, value_198)
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = _Cell(value_199)
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_151845____8f0bb978a4(state, value_200)
                                            _stmt_stack[-1].append(value_201)
                                            local_t2p_l1320_0e63055124_201 = value_201
                                            _roots.scopes[-1].append(local_t2p_l1320_0e63055124_201)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_203 = local_t2p_l1320_0e63055124_201
                                            value_204 = _Cell(value_203)
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = _Cell(-1.0)
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_153040____c77a5aa18d(state, value_204, value_205)
                                            _stmt_stack[-1].append(value_206)
                                            local_t2p_l1321_25514f801d_206 = value_206
                                            _roots.scopes[-1].append(local_t2p_l1321_25514f801d_206)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_208 = local_t2p_l1318_7602cd944c_190
                                            value_209 = _Cell(value_208)
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = local_t2p_l1319_8e6c12d567_193
                                            value_211 = _Cell(value_210)
                                            _stmt_stack[-1].append(value_211)
                                            value_212 = local_t2p_l1321_25514f801d_206
                                            value_213 = _Cell(value_212)
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = _Cell(True)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_209, value_211, value_213, value_214)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_216 = local_t2p_l1321_25514f801d_206
                                        value_217 = value_216
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = 0.0
                                    value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_219,))
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_218, value_221)
                                    value_223 = value_222
                                    value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_223,))
                                    _stmt_stack[-1].append(value_224)
                                    value_187 = value_224
                                else:
                                    value_225 = local_t2p_l1317_65ba9e4b78_182
                                    value_187 = value_225
                                value_226 = _roots.keep(value_187)
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_227)
                            if value_228:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_229 = local_t2p_l1298_908198bfe8_1.get()
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = _Cell(value_229)
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = _Cell("handleScopes")
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_230, value_231)
                                            _stmt_stack[-1].append(value_232)
                                            local_t2p_l1322_756a391089_232 = value_232
                                            _roots.scopes[-1].append(local_t2p_l1322_756a391089_232)
                                        with _roots.heap.statement_context:
                                            value_234 = local_t2p_l1322_756a391089_232
                                            value_235 = _Cell(value_234)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = "delete"
                                            value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_236,))
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = _Cell(value_237)
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_235, value_238)
                                            _stmt_stack[-1].append(value_239)
                                            local_t2p_l1323_d093f98300_239 = value_239
                                            _roots.scopes[-1].append(local_t2p_l1323_d093f98300_239)
                                        with _roots.heap.statement_context:
                                            value_241 = local_t2p_l1322_756a391089_232
                                            value_242 = _Cell(value_241)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = local_t2p_l1323_d093f98300_239
                                            value_244 = _Cell(value_243)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_242, value_244)
                                            _stmt_stack[-1].append(value_245)
                                            local_t2p_l1324_4e4b2a8f03_245 = value_245
                                            _roots.scopes[-1].append(local_t2p_l1324_4e4b2a8f03_245)
                                        value_247 = local_t2p_l1324_4e4b2a8f03_245
                                        value_248 = _Cell(value_247)
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = local_t2p_l1322_756a391089_232
                                        value_250 = _Cell(value_249)
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = local_t2p_l1323_d093f98300_239
                                        value_252 = _Cell(value_251)
                                        _stmt_stack[-1].append(value_252)
                                        def value_253():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_254 = local_t2p_l1300_e1827f414e_3.get()
                                                    _stmt_stack[-1].append(value_254)
                                                    value_255 = _Cell(value_254)
                                                    _stmt_stack[-1].append(value_255)
                                                    value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255)
                                                    _stmt_stack[-1].append(value_256)
                                                    value_257 = _Cell(value_256)
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = _Cell("store")
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_257, value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = _Cell(value_259)
                                                    _stmt_stack[-1].append(value_260)
                                                    value_261 = _roots.keep(_Vector([value_260], 1))
                                                    local_t2p_l1325_1b71715160_261 = _roots.bind(_Cell(value_261))
                                                value_263 = _roots.keep(local_t2p_l1325_1b71715160_261)
                                                value_264 = value_263
                                            return value_264
                                        value_265 = _roots.keep(value_253())
                                        value_266 = _Cell(value_265)
                                        _stmt_stack[-1].append(value_266)
                                        value_267 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_248, value_250, value_252, value_266)
                                        _stmt_stack[-1].append(value_267)
                                        value_268 = value_267
                                except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_269 = local_t2p_l1298_908198bfe8_1.get()
                        local_t2p_l1326_d8536add1b_269 = value_269
                        _roots.scopes[-1].append(local_t2p_l1326_d8536add1b_269)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_271 = local_t2p_l1326_d8536add1b_269
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = "releaseChildren"
                        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_273,))
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_272, value_275)
                        _stmt_stack[-1].append(value_276)
                        local_t2p_l1327_535037eea0_276 = value_276
                        _roots.scopes[-1].append(local_t2p_l1327_535037eea0_276)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_278 = local_t2p_l1326_d8536add1b_269
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = local_t2p_l1327_535037eea0_276
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_279, value_281)
                        _stmt_stack[-1].append(value_282)
                        local_t2p_l1328_df27689e03_282 = value_282
                        _roots.scopes[-1].append(local_t2p_l1328_df27689e03_282)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_284 = local_t2p_l1328_df27689e03_282
                    value_285 = _Cell(value_284)
                    _stmt_stack[-1].append(value_285)
                    value_286 = local_t2p_l1326_d8536add1b_269
                    value_287 = _Cell(value_286)
                    _stmt_stack[-1].append(value_287)
                    value_288 = local_t2p_l1327_535037eea0_276
                    value_289 = _Cell(value_288)
                    _stmt_stack[-1].append(value_289)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_290 = local_t2p_l1300_e1827f414e_3.get()
                            _stmt_stack[-1].append(value_290)
                            value_291 = _Cell(value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291)
                            _stmt_stack[-1].append(value_292)
                            value_293 = _Cell(value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell("children")
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_293, value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = _roots.keep(_Vector([value_296], 1))
                            local_t2p_l1329_27b9b079a7_297 = _roots.bind(_Cell(value_297))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_299 = _roots.keep(local_t2p_l1329_27b9b079a7_297)
                        value_300 = value_299
                    value_301 = _Cell(value_300)
                    _stmt_stack[-1].append(value_301)
                    value_302 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_285, value_287, value_289, value_301)
                    _stmt_stack[-1].append(value_302)
                    value_303 = value_302
            except (_Return, _Thrown) as _stmt_error:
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
                value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_304)
                return value_304
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_9956____ac1a4a0569 = False
def fn_resource_0_mjs_t2p_method_9956____ac1a4a0569(state, local_t2p_l1513_dfad8940a9_0, local_t2p_l1514_fb6db232c5_1, local_t2p_l1515_03dadc0f6a_2, local_t2p_l1516_06f61a9aa2_3, local_t2p_l1517_e1e7112b94_4):
    "Generated function: fn_resource_0_mjs_t2p_method_9956____ac1a4a0569"
    global _linked_fn_resource_0_mjs_t2p_method_9956____ac1a4a0569, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_9956____ac1a4a0569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_9956____ac1a4a0569 = True
    with state._heap.frame(state, (local_t2p_l1513_dfad8940a9_0, local_t2p_l1514_fb6db232c5_1, local_t2p_l1515_03dadc0f6a_2, local_t2p_l1516_06f61a9aa2_3, local_t2p_l1517_e1e7112b94_4,)) as _roots:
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
                                        value_6 = local_t2p_l1516_06f61a9aa2_3.get()
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = _Cell(value_6)
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell("factories")
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                        _stmt_stack[-1].append(value_9)
                                        local_t2p_l1518_a18278d261_9 = value_9
                                        _roots.scopes[-1].append(local_t2p_l1518_a18278d261_9)
                                    with _roots.heap.statement_context:
                                        value_11 = local_t2p_l1518_a18278d261_9
                                        value_12 = _Cell(value_11)
                                        _stmt_stack[-1].append(value_12)
                                        value_13 = "get"
                                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = _Cell(value_14)
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                        _stmt_stack[-1].append(value_16)
                                        local_t2p_l1519_3a6d5b8c39_16 = value_16
                                        _roots.scopes[-1].append(local_t2p_l1519_3a6d5b8c39_16)
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l1518_a18278d261_9
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l1519_3a6d5b8c39_16
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l1520_c39725d8eb_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l1520_c39725d8eb_22)
                                    value_24 = local_t2p_l1520_c39725d8eb_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l1518_a18278d261_9
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l1519_3a6d5b8c39_16
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = local_t2p_l1517_e1e7112b94_4.get()
                                            value_31 = _Cell(value_30)
                                            value_32 = _Vector([value_31], 1)
                                            local_t2p_l1521_01997123cb_32 = _roots.bind(_Cell(value_32))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_34 = _roots.keep(local_t2p_l1521_01997123cb_32)
                                        value_35 = value_34
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                local_t2p_l1522_212f692a1a_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l1522_212f692a1a_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l1522_212f692a1a_38
                            value_41 = value_40.tag
                            value_42 = value_41 == 0
                            value_43 = value_42
                            if not value_42:
                                value_44 = local_t2p_l1522_212f692a1a_38
                                value_45 = value_44.tag
                                value_46 = value_45 == 1
                                value_43 = value_46
                            if value_43:
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_48)
                                value_47 = value_48
                            else:
                                value_49 = local_t2p_l1522_212f692a1a_38
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("version")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_47 = value_52
                            value_53 = _roots.keep(value_47)
                        local_t2p_l1523_60ece38d42_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l1523_60ece38d42_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l1523_60ece38d42_53
                    value_56 = value_55.tag
                    value_57 = value_56 == 0
                    value_58 = value_57
                    if not value_57:
                        value_59 = local_t2p_l1523_60ece38d42_53
                        value_60 = value_59.tag
                        value_61 = value_60 == 1
                        value_58 = value_61
                    if value_58:
                        value_63 = 0.0
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_62 = value_64
                    else:
                        value_65 = local_t2p_l1523_60ece38d42_53
                        value_62 = value_65
                    value_66 = _roots.keep(value_62)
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

_linked_fn_resource_0_mjs_t2p_call_10168____4c5e687878 = False
def fn_resource_0_mjs_t2p_call_10168____4c5e687878(state, local_t2p_l1576_0335a5efcf_0, local_t2p_l1577_59efa7a20f_1, local_t2p_l1578_7ac6d9586f_2, local_t2p_l1579_8206e46504_3, local_t2p_l1580_1909955480_4):
    "Generated function: fn_resource_0_mjs_t2p_call_10168____4c5e687878"
    global _linked_fn_resource_0_mjs_t2p_call_10168____4c5e687878, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_10168____4c5e687878:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_10168____4c5e687878 = True
    with state._heap.frame(state, (local_t2p_l1576_0335a5efcf_0, local_t2p_l1577_59efa7a20f_1, local_t2p_l1578_7ac6d9586f_2, local_t2p_l1579_8206e46504_3, local_t2p_l1580_1909955480_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1576_0335a5efcf_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1577_59efa7a20f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1578_7ac6d9586f_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1579_8206e46504_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1580_1909955480_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_48257737a064.fn_resource_0_mjs_t2p_method_10168____9e0dc61eba(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_call_11067____83fb9ac327 = False
def fn_resource_0_mjs_t2p_call_11067____83fb9ac327(state, local_t2p_l1634_7cf79ce4ca_0, local_t2p_l1635_2082b84d04_1, local_t2p_l1636_4c9d6a5726_2, local_t2p_l1637_e0c92e45a2_3, local_t2p_l1638_d4f7f28a68_4, local_t2p_l1639_87f990c5d2_5, local_t2p_l1640_8725a5edfe_6):
    "Generated function: fn_resource_0_mjs_t2p_call_11067____83fb9ac327"
    global _linked_fn_resource_0_mjs_t2p_call_11067____83fb9ac327, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_11067____83fb9ac327:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_11067____83fb9ac327 = True
    with state._heap.frame(state, (local_t2p_l1634_7cf79ce4ca_0, local_t2p_l1635_2082b84d04_1, local_t2p_l1636_4c9d6a5726_2, local_t2p_l1637_e0c92e45a2_3, local_t2p_l1638_d4f7f28a68_4, local_t2p_l1639_87f990c5d2_5, local_t2p_l1640_8725a5edfe_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1634_7cf79ce4ca_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1635_2082b84d04_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1636_4c9d6a5726_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1640_8725a5edfe_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1637_e0c92e45a2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1638_d4f7f28a68_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1640_8725a5edfe_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_11067____4277eeb4b8(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_resource_0_mjs_t2p_call_14383____cb184fa51a = False
def fn_resource_0_mjs_t2p_call_14383____cb184fa51a(state, local_t2p_l1689_c3f853fbdd_0, local_t2p_l1690_235914cbbd_1, local_t2p_l1691_5103abea50_2, local_t2p_l1692_eda90cdc6e_3, local_t2p_l1693_155f42afa1_4, local_t2p_l1694_652d4f0a7a_5):
    "Generated function: fn_resource_0_mjs_t2p_call_14383____cb184fa51a"
    global _linked_fn_resource_0_mjs_t2p_call_14383____cb184fa51a, unit_8bbb157562b1, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_14383____cb184fa51a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_14383____cb184fa51a = True
    with state._heap.frame(state, (local_t2p_l1689_c3f853fbdd_0, local_t2p_l1690_235914cbbd_1, local_t2p_l1691_5103abea50_2, local_t2p_l1692_eda90cdc6e_3, local_t2p_l1693_155f42afa1_4, local_t2p_l1694_652d4f0a7a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1689_c3f853fbdd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1690_235914cbbd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1694_652d4f0a7a_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1691_5103abea50_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1692_eda90cdc6e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1694_652d4f0a7a_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_14383____caecd2cad4(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_10262____7062b09c88 = False
def fn_resource_0_mjs_t2p_call_10262____7062b09c88(state, local_t2p_l1936_768769824c_0, local_t2p_l1937_6f7a999de9_1, local_t2p_l1938_52ba017917_2, local_t2p_l1939_9246affe1b_3, local_t2p_l1940_2435d75da1_4):
    "Generated function: fn_resource_0_mjs_t2p_call_10262____7062b09c88"
    global _linked_fn_resource_0_mjs_t2p_call_10262____7062b09c88, unit_8bbb157562b1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_10262____7062b09c88:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_10262____7062b09c88 = True
    with state._heap.frame(state, (local_t2p_l1936_768769824c_0, local_t2p_l1937_6f7a999de9_1, local_t2p_l1938_52ba017917_2, local_t2p_l1939_9246affe1b_3, local_t2p_l1940_2435d75da1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1936_768769824c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1937_6f7a999de9_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1938_52ba017917_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1939_9246affe1b_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1940_2435d75da1_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1940_2435d75da1_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a75de213592d.fn_resource_0_mjs_t2p_method_10262____b7368f627c(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_resource_0_mjs_t2p_method_15075____c1bcbe0cf8 = False
def fn_resource_0_mjs_t2p_method_15075____c1bcbe0cf8(state, local_t2p_l2024_1b5c157ef9_0, local_t2p_l2025_8c86e5e9eb_1, local_t2p_l2026_c3ce8ca4e1_2, local_t2p_l2027_7b6740b37e_3, local_t2p_l2028_c3e23506d4_4):
    "Generated function: fn_resource_0_mjs_t2p_method_15075____c1bcbe0cf8"
    global _linked_fn_resource_0_mjs_t2p_method_15075____c1bcbe0cf8, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_15075____c1bcbe0cf8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_15075____c1bcbe0cf8 = True
    with state._heap.frame(state, (local_t2p_l2024_1b5c157ef9_0, local_t2p_l2025_8c86e5e9eb_1, local_t2p_l2026_c3ce8ca4e1_2, local_t2p_l2027_7b6740b37e_3, local_t2p_l2028_c3e23506d4_4,)) as _roots:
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
                                value_6 = local_t2p_l2027_7b6740b37e_3.get()
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell("records")
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l2029_00806345f5_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l2029_00806345f5_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l2029_00806345f5_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "get"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l2030_58e210c312_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l2030_58e210c312_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l2029_00806345f5_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l2030_58e210c312_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l2031_33834f0902_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2031_33834f0902_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l2031_33834f0902_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l2029_00806345f5_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l2030_58e210c312_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l2028_c3e23506d4_4.get()
                                    value_31 = _Cell(value_30)
                                    value_32 = _Vector([value_31], 1)
                                    local_t2p_l2032_92ed1c5f80_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l2032_92ed1c5f80_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = value_37
                        local_t2p_l2033_b77441ff6e_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l2033_b77441ff6e_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l2033_b77441ff6e_38
                    value_41 = value_40.tag
                    value_42 = value_41 == 0
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l2033_b77441ff6e_38
                        value_45 = value_44.tag
                        value_46 = value_45 == 1
                        value_43 = value_46
                    if value_43:
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_48)
                        value_47 = value_48
                    else:
                        value_49 = local_t2p_l2033_b77441ff6e_38
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("spec")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_47 = value_52
                    value_53 = _roots.keep(value_47)
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_15075____294c8ad2cc = False
def fn_resource_0_mjs_t2p_call_15075____294c8ad2cc(state, local_t2p_l2034_c298b8b38f_0, local_t2p_l2035_adac0e9c46_1, local_t2p_l2036_27cc9f395a_2, local_t2p_l2037_9cbfb3c1ef_3, local_t2p_l2038_28969877e9_4):
    "Generated function: fn_resource_0_mjs_t2p_call_15075____294c8ad2cc"
    global _linked_fn_resource_0_mjs_t2p_call_15075____294c8ad2cc, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_15075____294c8ad2cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_15075____294c8ad2cc = True
    with state._heap.frame(state, (local_t2p_l2034_c298b8b38f_0, local_t2p_l2035_adac0e9c46_1, local_t2p_l2036_27cc9f395a_2, local_t2p_l2037_9cbfb3c1ef_3, local_t2p_l2038_28969877e9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2034_c298b8b38f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2035_adac0e9c46_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2036_27cc9f395a_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2037_9cbfb3c1ef_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2038_28969877e9_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_resource_0_mjs_t2p_method_15075____c1bcbe0cf8(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_15766____cc4325684c = False
def fn_resource_0_mjs_t2p_fn_15766____cc4325684c(state, local_t2p_l2097_bcef4ff140_0, local_t2p_l2098_c450038df6_1, local_t2p_l2099_6c4d28240f_2, local_t2p_l2100_975617c521_3, local_t2p_l2101_1e0f983156_4, local_t2p_l2102_2598e014ed_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_15766____cc4325684c"
    global _linked_fn_resource_0_mjs_t2p_fn_15766____cc4325684c, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_15766____cc4325684c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_15766____cc4325684c = True
    with state._heap.frame(state, (local_t2p_l2097_bcef4ff140_0, local_t2p_l2098_c450038df6_1, local_t2p_l2099_6c4d28240f_2, local_t2p_l2100_975617c521_3, local_t2p_l2101_1e0f983156_4, local_t2p_l2102_2598e014ed_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l2103_5cfb7cc800_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2103_5cfb7cc800_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l2103_5cfb7cc800_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l2102_2598e014ed_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("registrant")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = 0.0
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_16,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_18)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_15, value_20)
                        value_22 = value_21
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_24)
                        if value_25:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l2104_b1b175acc2_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l2104_b1b175acc2_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = local_t2p_l2104_b1b175acc2_27
                                value_30 = value_29
                            value_26 = value_30
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_31)
                                    local_t2p_l2105_801448df85_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l2105_801448df85_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l2105_801448df85_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l2102_2598e014ed_5.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_34, value_35, value_40)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_42 = local_t2p_l2105_801448df85_31
                                value_43 = value_42
                            value_26 = value_43
                        value_44 = _Cell(value_26)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_10, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l2103_5cfb7cc800_7
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l2102_2598e014ed_5.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("options")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("key")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = 0.0
                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_56,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_58)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_55, value_60)
                        value_62 = value_61
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_64)
                        if value_65:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_67)
                                    local_t2p_l2106_051697abad_67 = value_67
                                    _roots.scopes[-1].append(local_t2p_l2106_051697abad_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_69 = local_t2p_l2106_051697abad_67
                                value_70 = value_69
                            value_66 = value_70
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l2107_a0cbf44aea_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l2107_a0cbf44aea_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l2107_a0cbf44aea_71
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("key")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = local_t2p_l2102_2598e014ed_5.get()
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("options")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_77, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("key")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_74, value_75, value_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_85 = local_t2p_l2107_a0cbf44aea_71
                                value_86 = value_85
                            value_66 = value_86
                        value_87 = _Cell(value_66)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_47, value_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l2103_5cfb7cc800_7
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l2102_2598e014ed_5.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("options")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("id")
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_95, value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        with _roots.heap.scope_context:
                            try:
                                value_99 = 0.0
                                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_99,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_101)
                            value_102 = value_101
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_98, value_103)
                        value_105 = value_104
                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_105,))
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_107)
                        if value_108:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_110)
                                    local_t2p_l2108_9e66f3446d_110 = value_110
                                    _roots.scopes[-1].append(local_t2p_l2108_9e66f3446d_110)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_112 = local_t2p_l2108_9e66f3446d_110
                                value_113 = value_112
                            value_109 = value_113
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_114)
                                    local_t2p_l2109_5d405c40ec_114 = value_114
                                    _roots.scopes[-1].append(local_t2p_l2109_5d405c40ec_114)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l2109_5d405c40ec_114
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("id")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l2102_2598e014ed_5.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("options")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_120, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell("id")
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_123, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_117, value_118, value_126)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_128 = local_t2p_l2109_5d405c40ec_114
                                value_129 = value_128
                            value_109 = value_129
                        value_130 = _Cell(value_109)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_90, value_130)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l2103_5cfb7cc800_7
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l2102_2598e014ed_5.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("options")
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_135, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("order")
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        with _roots.heap.scope_context:
                            try:
                                value_142 = 0.0
                                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_142,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_144)
                            value_145 = value_144
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_141, value_146)
                        value_148 = value_147
                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_148,))
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_150)
                        if value_151:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_153)
                                    local_t2p_l2110_cc7109ba0f_153 = value_153
                                    _roots.scopes[-1].append(local_t2p_l2110_cc7109ba0f_153)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_155 = local_t2p_l2110_cc7109ba0f_153
                                value_156 = value_155
                            value_152 = value_156
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_157 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_157)
                                    local_t2p_l2111_6ade49251f_157 = value_157
                                    _roots.scopes[-1].append(local_t2p_l2111_6ade49251f_157)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l2111_6ade49251f_157
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell("order")
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = local_t2p_l2102_2598e014ed_5.get()
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell("options")
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_163, value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("order")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_166, value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_160, value_161, value_169)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_171 = local_t2p_l2111_6ade49251f_157
                                value_172 = value_171
                            value_152 = value_172
                        value_173 = _Cell(value_152)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_133, value_173)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l2103_5cfb7cc800_7
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell("priority")
                        _stmt_stack[-1].append(value_177)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_178 = local_t2p_l2102_2598e014ed_5.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell("options")
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_179, value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell("priority")
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_182, value_183)
                                _stmt_stack[-1].append(value_184)
                                local_t2p_l2112_efb6af0976_184 = value_184
                                _roots.scopes[-1].append(local_t2p_l2112_efb6af0976_184)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_186 = local_t2p_l2112_efb6af0976_184
                            value_187 = value_186.tag
                            value_188 = value_187 == 0
                            value_189 = value_188
                            if not value_188:
                                value_190 = local_t2p_l2112_efb6af0976_184
                                value_191 = value_190.tag
                                value_192 = value_191 == 1
                                value_189 = value_192
                            if value_189:
                                value_194 = 0.0
                                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_194,))
                                _stmt_stack[-1].append(value_195)
                                value_193 = value_195
                            else:
                                value_196 = local_t2p_l2112_efb6af0976_184
                                value_193 = value_196
                            value_197 = _roots.keep(value_193)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_176, value_177, value_198)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_200 = local_t2p_l2103_5cfb7cc800_7
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell("active")
                        _stmt_stack[-1].append(value_202)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_203 = local_t2p_l2098_c450038df6_1.get()
                                _stmt_stack[-1].append(value_203)
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204)
                                _stmt_stack[-1].append(value_205)
                                local_t2p_l2113_72e716c4eb_205 = value_205
                                _roots.scopes[-1].append(local_t2p_l2113_72e716c4eb_205)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_207 = local_t2p_l2113_72e716c4eb_205
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = "has"
                                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_209,))
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_208, value_211)
                                _stmt_stack[-1].append(value_212)
                                local_t2p_l2114_3c49b0c4ba_212 = value_212
                                _roots.scopes[-1].append(local_t2p_l2114_3c49b0c4ba_212)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_214 = local_t2p_l2113_72e716c4eb_205
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = local_t2p_l2114_3c49b0c4ba_212
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_215, value_217)
                                _stmt_stack[-1].append(value_218)
                                local_t2p_l2115_20f3613a15_218 = value_218
                                _roots.scopes[-1].append(local_t2p_l2115_20f3613a15_218)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_220 = local_t2p_l2115_20f3613a15_218
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            value_222 = local_t2p_l2113_72e716c4eb_205
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = local_t2p_l2114_3c49b0c4ba_212
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            with _roots.heap.scope_context:
                                try:
                                    value_226 = local_t2p_l2102_2598e014ed_5.get()
                                    value_227 = _Cell(value_226)
                                    value_228 = _Vector([value_227], 1)
                                    local_t2p_l2116_a66c5806b9_228 = _roots.bind(_Cell(value_228))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_230 = _roots.keep(local_t2p_l2116_a66c5806b9_228)
                                value_231 = value_230
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_221, value_223, value_225, value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_201, value_202, value_235)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_237 = local_t2p_l2103_5cfb7cc800_7
                    value_238 = value_237
                _roots.operands[0].append(value_238)
                return value_238
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_16363____abac6b2e11 = False
def fn_resource_0_mjs_t2p_fn_16363____abac6b2e11(state, local_t2p_l2201_f1a41e2beb_0, local_t2p_l2202_b1dbdc3107_1, local_t2p_l2203_03124d8564_2, local_t2p_l2204_b1cee2ea92_3, local_t2p_l2205_6b8e7f2aa9_4, local_t2p_l2206_50b2a06aa9_5, local_t2p_l2207_7e6b794f58_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_16363____abac6b2e11"
    global _linked_fn_resource_0_mjs_t2p_fn_16363____abac6b2e11, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_16363____abac6b2e11:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_16363____abac6b2e11 = True
    with state._heap.frame(state, (local_t2p_l2201_f1a41e2beb_0, local_t2p_l2202_b1dbdc3107_1, local_t2p_l2203_03124d8564_2, local_t2p_l2204_b1cee2ea92_3, local_t2p_l2205_6b8e7f2aa9_4, local_t2p_l2206_50b2a06aa9_5, local_t2p_l2207_7e6b794f58_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2207_7e6b794f58_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2208_2e513eded3_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l2209_153e489c1a_11 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_13 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l2208_2e513eded3_10.get()
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_16, value_17)
                                    _stmt_stack[-1].append(value_18)
                                    local_t2p_l2209_153e489c1a_11.value = value_18
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_14:
                                if value_14.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2210_b4a30a906c_18 = _roots.bind(_Cell(value_14.value))
                                        with _roots.heap.statement_context:
                                            value_20 = None
                                            try:
                                                try:
                                                    def value_22():
                                                        with _roots.heap.statement_context:
                                                            value_23 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_25 = local_t2p_l2208_2e513eded3_10.get()
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = _Cell(value_25)
                                                                        _stmt_stack[-1].append(value_26)
                                                                        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_26)
                                                                except _Thrown as value_24:
                                                                    if value_24.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l2211_88f19e068a_27 = _roots.bind(_Cell(value_24.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_24:
                                                                value_23 = value_24
                                                            if not isinstance(value_23, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_23):
                                                                        pass
                                                                except BaseException as value_24:
                                                                    value_23 = value_24
                                                            if value_23 is not None:
                                                                raise value_23
                                                    value_22()
                                                except _Thrown as value_21:
                                                    if value_21.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2212_cbd54913f3_28 = _roots.bind(_Cell(value_21.value))
                                                    else:
                                                        raise
                                            except BaseException as value_21:
                                                value_20 = value_21
                                            if not isinstance(value_20, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_20):
                                                        pass
                                                except BaseException as value_21:
                                                    value_20 = value_21
                                            if value_20 is not None:
                                                raise value_20
                                        _stmt_stack.append([])
                                        try:
                                            value_30 = local_t2p_l2210_b4a30a906c_18.get()
                                            _stmt_stack[-1].append(value_30)
                                            raise _Thrown("_exception_1aae260824799b", value_30, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_14:
                            value_13 = value_14
                        if not isinstance(value_13, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_13):
                                    pass
                            except BaseException as value_14:
                                value_13 = value_14
                        if value_13 is not None:
                            raise value_13
                    value_31 = local_t2p_l2209_153e489c1a_11.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = value_31
                local_t2p_l2213_3f617efb4d_32 = value_32
                _roots.scopes[-1].append(local_t2p_l2213_3f617efb4d_32)
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l2208_2e513eded3_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(1.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_35, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = _Cell("node")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l2214_f5d40c78d1_40 = value_40
                _roots.scopes[-1].append(local_t2p_l2214_f5d40c78d1_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l2214_f5d40c78d1_40
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2202_b1dbdc3107_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l2213_3f617efb4d_32
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("Set")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(True)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l2203_03124d8564_2.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _roots.keep(_Vector([value_59], 1))
                                        local_t2p_l2215_cc92003ec6_60 = _roots.bind(_Cell(value_60))
                                    value_62 = _roots.keep(local_t2p_l2215_cc92003ec6_60)
                                    value_63 = value_62
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _roots.keep(_Vector([value_66], 1))
                                local_t2p_l2216_a79b808d12_67 = _roots.bind(_Cell(value_67))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = _roots.keep(local_t2p_l2216_a79b808d12_67)
                            value_70 = value_69
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_55, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _roots.keep(_Vector([value_51, value_73], 2))
                        local_t2p_l2217_917c6f84b1_74 = _roots.bind(_Cell(value_74))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = _roots.keep(local_t2p_l2217_917c6f84b1_74)
                    value_77 = value_76
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(True)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_47, value_49, value_78, value_79, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_82)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l2214_f5d40c78d1_40
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                with _roots.heap.scope_context:
                    try:
                        value_88 = 0.0
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_88,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_90)
                    value_91 = value_90
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_87, value_92)
                value_94 = value_93
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_94,))
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_96)
                if value_97:
                    with _roots.heap.scope_context:
                        try:
                            value_99 = _Vector([], 0)
                            local_t2p_l2218_286f39190c_99 = _roots.bind(_Cell(value_99))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_101 = _roots.keep(local_t2p_l2218_286f39190c_99)
                        value_102 = value_101
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_103)
                    _stmt_stack[-1].append(value_104)
                    value_98 = value_104
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l2214_f5d40c78d1_40
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _roots.keep(_Vector([value_108], 1))
                            local_t2p_l2219_71a3c29293_109 = _roots.bind(_Cell(value_109))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_111 = _roots.keep(local_t2p_l2219_71a3c29293_109)
                        value_112 = value_111
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_113)
                    _stmt_stack[-1].append(value_114)
                    value_98 = value_114
                raise _Return(value_98)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_115)
                raise _Return(value_115)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_17073____ffe20f7606 = False
def fn_resource_0_mjs_t2p_method_17073____ffe20f7606(state, local_t2p_l2372_3a7d05a3f5_0, local_t2p_l2373_178bcb7a1e_1, local_t2p_l2374_81b193bfd9_2, local_t2p_l2375_4d6e20cb2e_3, local_t2p_l2376_82adad8ebe_4):
    "Generated function: fn_resource_0_mjs_t2p_method_17073____ffe20f7606"
    global _linked_fn_resource_0_mjs_t2p_method_17073____ffe20f7606, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_17073____ffe20f7606:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_17073____ffe20f7606 = True
    with state._heap.frame(state, (local_t2p_l2372_3a7d05a3f5_0, local_t2p_l2373_178bcb7a1e_1, local_t2p_l2374_81b193bfd9_2, local_t2p_l2375_4d6e20cb2e_3, local_t2p_l2376_82adad8ebe_4,)) as _roots:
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
                                        value_6 = local_t2p_l2375_4d6e20cb2e_3.get()
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = _Cell(value_6)
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell("records")
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                        _stmt_stack[-1].append(value_9)
                                        local_t2p_l2377_fdca215500_9 = value_9
                                        _roots.scopes[-1].append(local_t2p_l2377_fdca215500_9)
                                    with _roots.heap.statement_context:
                                        value_11 = local_t2p_l2377_fdca215500_9
                                        value_12 = _Cell(value_11)
                                        _stmt_stack[-1].append(value_12)
                                        value_13 = "get"
                                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = _Cell(value_14)
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                        _stmt_stack[-1].append(value_16)
                                        local_t2p_l2378_e598130898_16 = value_16
                                        _roots.scopes[-1].append(local_t2p_l2378_e598130898_16)
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l2377_fdca215500_9
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l2378_e598130898_16
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l2379_235b47e7fe_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l2379_235b47e7fe_22)
                                    value_24 = local_t2p_l2379_235b47e7fe_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l2377_fdca215500_9
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l2378_e598130898_16
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = local_t2p_l2376_82adad8ebe_4.get()
                                            value_31 = _Cell(value_30)
                                            value_32 = _Vector([value_31], 1)
                                            local_t2p_l2380_79e4731f5d_32 = _roots.bind(_Cell(value_32))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_34 = _roots.keep(local_t2p_l2380_79e4731f5d_32)
                                        value_35 = value_34
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                local_t2p_l2381_bec785af05_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l2381_bec785af05_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l2381_bec785af05_38
                            value_41 = value_40.tag
                            value_42 = value_41 == 0
                            value_43 = value_42
                            if not value_42:
                                value_44 = local_t2p_l2381_bec785af05_38
                                value_45 = value_44.tag
                                value_46 = value_45 == 1
                                value_43 = value_46
                            if value_43:
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_48)
                                value_47 = value_48
                            else:
                                value_49 = local_t2p_l2381_bec785af05_38
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("declarationEpoch")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_47 = value_52
                            value_53 = _roots.keep(value_47)
                        local_t2p_l2382_e4f1ef2514_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l2382_e4f1ef2514_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l2382_e4f1ef2514_53
                    value_56 = value_55.tag
                    value_57 = value_56 == 0
                    value_58 = value_57
                    if not value_57:
                        value_59 = local_t2p_l2382_e4f1ef2514_53
                        value_60 = value_59.tag
                        value_61 = value_60 == 1
                        value_58 = value_61
                    if value_58:
                        value_63 = 0.0
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_62 = value_64
                    else:
                        value_65 = local_t2p_l2382_e4f1ef2514_53
                        value_62 = value_65
                    value_66 = _roots.keep(value_62)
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

_linked_fn_resource_0_mjs_t2p_call_18015____a398c1c2ed = False
def fn_resource_0_mjs_t2p_call_18015____a398c1c2ed(state, local_t2p_l2577_5dbd7d6354_0, local_t2p_l2578_5d88f8a45d_1, local_t2p_l2579_b61526281f_2, local_t2p_l2580_19b44a1460_3, local_t2p_l2581_f154437e68_4, local_t2p_l2582_efe31122bf_5, local_t2p_l2583_dabd083a48_6):
    "Generated function: fn_resource_0_mjs_t2p_call_18015____a398c1c2ed"
    global _linked_fn_resource_0_mjs_t2p_call_18015____a398c1c2ed, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_18015____a398c1c2ed:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_18015____a398c1c2ed = True
    with state._heap.frame(state, (local_t2p_l2577_5dbd7d6354_0, local_t2p_l2578_5d88f8a45d_1, local_t2p_l2579_b61526281f_2, local_t2p_l2580_19b44a1460_3, local_t2p_l2581_f154437e68_4, local_t2p_l2582_efe31122bf_5, local_t2p_l2583_dabd083a48_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2577_5dbd7d6354_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2578_5d88f8a45d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2579_b61526281f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2583_dabd083a48_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2580_19b44a1460_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2581_f154437e68_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_18015____810cc29dc1(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_method_17959____ad6517492f = False
def fn_resource_0_mjs_t2p_method_17959____ad6517492f(state, local_t2p_l2584_b154e8de5a_0, local_t2p_l2585_fc2b3daa9a_1, local_t2p_l2586_cf1c9b0c7a_2, local_t2p_l2587_8e0a1c6a47_3, local_t2p_l2588_fa62c119a8_4):
    "Generated function: fn_resource_0_mjs_t2p_method_17959____ad6517492f"
    global _linked_fn_resource_0_mjs_t2p_method_17959____ad6517492f, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_17959____ad6517492f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_17959____ad6517492f = True
    with state._heap.frame(state, (local_t2p_l2584_b154e8de5a_0, local_t2p_l2585_fc2b3daa9a_1, local_t2p_l2586_cf1c9b0c7a_2, local_t2p_l2587_8e0a1c6a47_3, local_t2p_l2588_fa62c119a8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2587_8e0a1c6a47_3.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("entryErrorListeners")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2589_df2f43f6e6_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2589_df2f43f6e6_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2589_df2f43f6e6_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "add"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2590_bb4a26d32c_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2590_bb4a26d32c_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2589_df2f43f6e6_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2590_bb4a26d32c_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2591_aaceddaff7_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2591_aaceddaff7_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2591_aaceddaff7_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2589_df2f43f6e6_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2590_bb4a26d32c_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2588_fa62c119a8_4.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l2592_7f88551ed6_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l2592_7f88551ed6_32)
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
                value_44 = local_t2p_l2584_b154e8de5a_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l2587_8e0a1c6a47_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l2588_fa62c119a8_4.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn_resource_0_mjs_t2p_call_18015____a398c1c2ed(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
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
                    return _Function(fn_resource_0_mjs_t2p_call_18015____a398c1c2ed, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_18015____a398c1c2ed), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_fn_19194____2dbc30386f = False
def fn_resource_0_mjs_t2p_fn_19194____2dbc30386f(state, local_t2p_l2730_ab07790db6_0, local_t2p_l2731_31cfe86c7f_1, local_t2p_l2732_79cec42f0e_2, local_t2p_l2733_78d7a10d67_3, local_t2p_l2734_635ad4ada6_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_19194____2dbc30386f"
    global _linked_fn_resource_0_mjs_t2p_fn_19194____2dbc30386f, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_19194____2dbc30386f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_19194____2dbc30386f = True
    with state._heap.frame(state, (local_t2p_l2730_ab07790db6_0, local_t2p_l2731_31cfe86c7f_1, local_t2p_l2732_79cec42f0e_2, local_t2p_l2733_78d7a10d67_3, local_t2p_l2734_635ad4ada6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = _Vector([], 0)
                                local_t2p_l2735_c034ba3038_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = _roots.keep(local_t2p_l2735_c034ba3038_6)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = local_t2p_l2731_31cfe86c7f_1.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("listeners")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_9, value_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l2735_c034ba3038_6)
                            value_17 = value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l2736_cb9a03fa13_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l2736_cb9a03fa13_21.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(0.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_24, value_25)
                        local_t2p_l2737_844783ef6a_26 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l2737_844783ef6a_26
                                            value_31 = value_30 >= 0.0
                                            value_32 = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_32:
                                            break
                                        try:
                                            def value_33():
                                                nonlocal local_t2p_l2737_844783ef6a_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l2736_cb9a03fa13_21.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = local_t2p_l2737_844783ef6a_26
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_35, value_37)
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l2738_8852c151a6_38 = value_38
                                                        _roots.scopes[-1].append(local_t2p_l2738_8852c151a6_38)
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l2738_8852c151a6_38
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_44 = _Vector([], 0)
                                                                local_t2p_l2739_4a749b00f8_44 = _roots.bind(_Cell(value_44))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_46 = _roots.keep(local_t2p_l2739_4a749b00f8_44)
                                                            value_47 = value_46
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell("listener")
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(True)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_41, value_43, value_48, value_49, value_50)
                                                        _stmt_stack[-1].append(value_51)
                                            value_33()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_52():
                                                nonlocal local_t2p_l2737_844783ef6a_26
                                                _stmt_stack.append([])
                                                try:
                                                    value_53 = local_t2p_l2736_cb9a03fa13_21.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l2737_844783ef6a_26
                                                    value_56 = value_55 + 1.0
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_54, value_57)
                                                    local_t2p_l2737_844783ef6a_26 = value_58
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_52()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_29:
                                if value_29.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2740_876a097b68_58 = _roots.bind(_Cell(value_29.value))
                                        with _roots.heap.statement_context:
                                            value_60 = None
                                            try:
                                                try:
                                                    def value_62():
                                                        nonlocal local_t2p_l2737_844783ef6a_26
                                                        with _roots.heap.statement_context:
                                                            value_63 = local_t2p_l2736_cb9a03fa13_21.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_64)
                                                    value_62()
                                                except _Thrown as value_61:
                                                    if value_61.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2741_3ccf936f28_65 = _roots.bind(_Cell(value_61.value))
                                                    else:
                                                        raise
                                            except BaseException as value_61:
                                                value_60 = value_61
                                            if not isinstance(value_60, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_60):
                                                        pass
                                                except BaseException as value_61:
                                                    value_60 = value_61
                                            if value_60 is not None:
                                                raise value_60
                                        _stmt_stack.append([])
                                        try:
                                            value_67 = local_t2p_l2740_876a097b68_58.get()
                                            _stmt_stack[-1].append(value_67)
                                            raise _Thrown("_exception_1aae260824799b", value_67, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_29:
                            value_28 = value_29
                        if not isinstance(value_28, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_28):
                                    _stmt_stack.append([])
                                    try:
                                        value_68 = local_t2p_l2736_cb9a03fa13_21.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_69)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_29:
                                value_28 = value_29
                        if value_28 is not None:
                            raise value_28
            _stmt_stack.append([])
            try:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_71)
                raise _Return(value_71)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_method_19517____27500a9b8c = False
def fn_resource_0_mjs_t2p_method_19517____27500a9b8c(state, local_t2p_l2825_7f01bf7a72_0, local_t2p_l2826_4d5ee6d41e_1, local_t2p_l2827_437ffdb266_2, local_t2p_l2828_43e9d7cc39_3):
    "Generated function: fn_resource_0_mjs_t2p_method_19517____27500a9b8c"
    global _linked_fn_resource_0_mjs_t2p_method_19517____27500a9b8c, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_19517____27500a9b8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_19517____27500a9b8c = True
    with state._heap.frame(state, (local_t2p_l2825_7f01bf7a72_0, local_t2p_l2826_4d5ee6d41e_1, local_t2p_l2827_437ffdb266_2, local_t2p_l2828_43e9d7cc39_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("dirty")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2829_46c3f3d9ea_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2829_46c3f3d9ea_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_9 = local_t2p_l2828_43e9d7cc39_3.get()
                        local_t2p_l2830_06e9b8a91d_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2830_06e9b8a91d_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_11 = "flushScheduled"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        local_t2p_l2831_ff698e289d_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2831_ff698e289d_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_14 = False
                            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                            local_t2p_l2832_bc805943a5_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l2832_bc805943a5_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l2830_06e9b8a91d_9
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l2831_ff698e289d_12
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l2832_bc805943a5_15
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(True)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_18, value_20, value_22, value_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_25 = local_t2p_l2832_bc805943a5_15
                        value_26 = value_25
                    value_27 = _roots.keep(value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2829_46c3f3d9ea_7
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l2833_48273588a6_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = _roots.keep(local_t2p_l2833_48273588a6_30)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l2828_43e9d7cc39_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("dirty")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_33, value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l2833_48273588a6_30)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = local_t2p_l2828_43e9d7cc39_3.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("dirty")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l2834_9e271826bf_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l2834_9e271826bf_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l2834_9e271826bf_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "clear"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l2835_b54cb63013_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l2835_b54cb63013_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l2834_9e271826bf_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l2835_b54cb63013_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l2836_8b350e58bf_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l2836_8b350e58bf_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l2836_8b350e58bf_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2834_9e271826bf_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l2835_b54cb63013_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        try:
                            value_70 = _Vector([], 0)
                            local_t2p_l2837_08f82a80b7_70 = _roots.bind(_Cell(value_70))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l2837_08f82a80b7_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_65, value_67, value_69, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
            except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = local_t2p_l2829_46c3f3d9ea_7
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l2838_670635f262_81 = _roots.bind(_Cell(value_81))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l2838_670635f262_81.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(0.0)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_84, value_85)
                        local_t2p_l2839_c79ffa820d_86 = value_86
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_88 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_90 = local_t2p_l2839_c79ffa820d_86
                                            value_91 = value_90 >= 0.0
                                            value_92 = value_91
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_92:
                                            break
                                        try:
                                            def value_93():
                                                nonlocal local_t2p_l2839_c79ffa820d_86
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l2838_670635f262_81.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = local_t2p_l2839_c79ffa820d_86
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_95, value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        local_t2p_l2840_81ff64ef66_98 = value_98
                                                        _roots.scopes[-1].append(local_t2p_l2840_81ff64ef66_98)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_100 = _Vector([], 0)
                                                                        local_t2p_l2841_db0f8ef34d_100 = _roots.bind(_Cell(value_100))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_102 = _roots.keep(local_t2p_l2841_db0f8ef34d_100)
                                                                        value_103 = _Cell(value_102)
                                                                        _stmt_stack[-1].append(value_103)
                                                                        value_104 = local_t2p_l2840_81ff64ef66_98
                                                                        value_105 = _Cell(value_104)
                                                                        _stmt_stack[-1].append(value_105)
                                                                        value_106 = _Cell("listeners")
                                                                        _stmt_stack[-1].append(value_106)
                                                                        value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_105, value_106)
                                                                        _stmt_stack[-1].append(value_107)
                                                                        value_108 = _Cell(value_107)
                                                                        _stmt_stack[-1].append(value_108)
                                                                        value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_103, value_108)
                                                                    value_110 = _roots.keep(local_t2p_l2841_db0f8ef34d_100)
                                                                    value_111 = value_110
                                                                value_112 = _Cell(value_111)
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_112)
                                                                _stmt_stack[-1].append(value_113)
                                                                value_114 = _Cell(value_113)
                                                                _stmt_stack[-1].append(value_114)
                                                                value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_114)
                                                                _stmt_stack[-1].append(value_115)
                                                                local_t2p_l2842_8fdfd07cf8_115 = _roots.bind(_Cell(value_115))
                                                            with _roots.heap.statement_context:
                                                                value_117 = local_t2p_l2842_8fdfd07cf8_115.get()
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = _Cell(value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_118, value_119)
                                                                local_t2p_l2843_3e13e3fdcc_120 = value_120
                                                            with _roots.heap.statement_context:
                                                                value_122 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_124 = local_t2p_l2843_3e13e3fdcc_120
                                                                                    value_125 = value_124 >= 0.0
                                                                                    value_126 = value_125
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_126:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_127 = local_t2p_l2842_8fdfd07cf8_115.get()
                                                                                            _stmt_stack[-1].append(value_127)
                                                                                            value_128 = _Cell(value_127)
                                                                                            _stmt_stack[-1].append(value_128)
                                                                                            value_129 = local_t2p_l2843_3e13e3fdcc_120
                                                                                            value_130 = _Cell(value_129)
                                                                                            _stmt_stack[-1].append(value_130)
                                                                                            value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_128, value_130)
                                                                                            _stmt_stack[-1].append(value_131)
                                                                                            local_t2p_l2844_52f5119ac8_131 = value_131
                                                                                            _roots.scopes[-1].append(local_t2p_l2844_52f5119ac8_131)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_133 = local_t2p_l2844_52f5119ac8_131
                                                                                            value_134 = _Cell(value_133)
                                                                                            _stmt_stack[-1].append(value_134)
                                                                                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                                                            _stmt_stack[-1].append(value_135)
                                                                                            value_136 = _Cell(value_135)
                                                                                            _stmt_stack[-1].append(value_136)
                                                                                            def value_137():
                                                                                                nonlocal local_t2p_l2839_c79ffa820d_86, local_t2p_l2843_3e13e3fdcc_120
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_138 = _Vector([], 0)
                                                                                                        local_t2p_l2845_44f7e27253_138 = _roots.bind(_Cell(value_138))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_140 = _roots.keep(local_t2p_l2845_44f7e27253_138)
                                                                                                    value_141 = value_140
                                                                                                return value_141
                                                                                            value_142 = _roots.keep(value_137())
                                                                                            value_143 = _Cell(value_142)
                                                                                            _stmt_stack[-1].append(value_143)
                                                                                            value_144 = _Cell("fn")
                                                                                            _stmt_stack[-1].append(value_144)
                                                                                            value_145 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_145)
                                                                                            value_146 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_134, value_136, value_143, value_144, value_145)
                                                                                            _stmt_stack[-1].append(value_146)
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_147 = local_t2p_l2842_8fdfd07cf8_115.get()
                                                                                        _stmt_stack[-1].append(value_147)
                                                                                        value_148 = _Cell(value_147)
                                                                                        _stmt_stack[-1].append(value_148)
                                                                                        value_149 = local_t2p_l2843_3e13e3fdcc_120
                                                                                        value_150 = value_149 + 1.0
                                                                                        value_151 = _Cell(value_150)
                                                                                        _stmt_stack[-1].append(value_151)
                                                                                        value_152 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_148, value_151)
                                                                                        local_t2p_l2843_3e13e3fdcc_120 = value_152
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_123:
                                                                        if value_123.type_key == "_exception_1aae260824799b":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l2846_5d05969dbe_152 = _roots.bind(_Cell(value_123.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_154 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_156():
                                                                                                nonlocal local_t2p_l2839_c79ffa820d_86, local_t2p_l2843_3e13e3fdcc_120
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_157 = local_t2p_l2842_8fdfd07cf8_115.get()
                                                                                                    _stmt_stack[-1].append(value_157)
                                                                                                    value_158 = _Cell(value_157)
                                                                                                    _stmt_stack[-1].append(value_158)
                                                                                                    value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_158)
                                                                                            value_156()
                                                                                        except _Thrown as value_155:
                                                                                            if value_155.type_key == "_exception_1aae260824799b":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l2847_1a874daf27_159 = _roots.bind(_Cell(value_155.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_155:
                                                                                        value_154 = value_155
                                                                                    if not isinstance(value_154, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_154):
                                                                                                pass
                                                                                        except BaseException as value_155:
                                                                                            value_154 = value_155
                                                                                    if value_154 is not None:
                                                                                        raise value_154
                                                                                with _roots.heap.statement_context:
                                                                                    value_161 = local_t2p_l2846_5d05969dbe_152.get()
                                                                                    _stmt_stack[-1].append(value_161)
                                                                                    raise _Thrown("_exception_1aae260824799b", value_161, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_123:
                                                                    value_122 = value_123
                                                                if not isinstance(value_122, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_122):
                                                                            with _roots.heap.statement_context:
                                                                                value_162 = local_t2p_l2842_8fdfd07cf8_115.get()
                                                                                _stmt_stack[-1].append(value_162)
                                                                                value_163 = _Cell(value_162)
                                                                                _stmt_stack[-1].append(value_163)
                                                                                value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_163)
                                                                    except BaseException as value_123:
                                                                        value_122 = value_123
                                                                if value_122 is not None:
                                                                    raise value_122
                                            value_93()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_165():
                                                nonlocal local_t2p_l2839_c79ffa820d_86
                                                _stmt_stack.append([])
                                                try:
                                                    value_166 = local_t2p_l2838_670635f262_81.get()
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = local_t2p_l2839_c79ffa820d_86
                                                    value_169 = value_168 + 1.0
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_167, value_170)
                                                    local_t2p_l2839_c79ffa820d_86 = value_171
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_165()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_89:
                                if value_89.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2848_528ff7f745_171 = _roots.bind(_Cell(value_89.value))
                                        with _roots.heap.statement_context:
                                            value_173 = None
                                            try:
                                                try:
                                                    def value_175():
                                                        nonlocal local_t2p_l2839_c79ffa820d_86
                                                        with _roots.heap.statement_context:
                                                            value_176 = local_t2p_l2838_670635f262_81.get()
                                                            _stmt_stack[-1].append(value_176)
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_177)
                                                    value_175()
                                                except _Thrown as value_174:
                                                    if value_174.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2849_08d6962231_178 = _roots.bind(_Cell(value_174.value))
                                                    else:
                                                        raise
                                            except BaseException as value_174:
                                                value_173 = value_174
                                            if not isinstance(value_173, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_173):
                                                        pass
                                                except BaseException as value_174:
                                                    value_173 = value_174
                                            if value_173 is not None:
                                                raise value_173
                                        _stmt_stack.append([])
                                        try:
                                            value_180 = local_t2p_l2848_528ff7f745_171.get()
                                            _stmt_stack[-1].append(value_180)
                                            raise _Thrown("_exception_1aae260824799b", value_180, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_89:
                            value_88 = value_89
                        if not isinstance(value_88, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_88):
                                    _stmt_stack.append([])
                                    try:
                                        value_181 = local_t2p_l2838_670635f262_81.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_182)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_89:
                                value_88 = value_89
                        if value_88 is not None:
                            raise value_88
            _stmt_stack.append([])
            try:
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_184)
                raise _Return(value_184)
            except (_Return, _Thrown) as _stmt_error:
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
