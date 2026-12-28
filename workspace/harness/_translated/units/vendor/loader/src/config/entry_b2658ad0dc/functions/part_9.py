# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc, unit_8708833b1cd3
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_5ae70de6cc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d78dd7a9cf = True
    with state._heap.frame(state, (local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l124_90f030d837_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ctx")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_4, value_5)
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
            try:
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9, unit_02e8c38ac988, unit_51fda80c043a, unit_5f1acd6a945c, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9 = True
    with state._heap.frame(state, (local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("id")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l130_57da4bd172_5 = value_5
                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l130_57da4bd172_5
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l129_56603719a4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("options")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("id")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l129_56603719a4_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("parent")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("tree")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("ctx")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("fiber")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("entry")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_34)
                if value_35:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l129_56603719a4_1.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("parent")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell("tree")
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_40, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_43, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell("fiber")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_46, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell("entry")
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_49, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell("id")
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_52, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell("EntryTree")
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell("EntryTree")
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_57, value_58, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("sep")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_61, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_55, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l130_57da4bd172_5
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_66, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l131_8161343142_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l131_8161343142_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l130_57da4bd172_5
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l131_8161343142_71
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_74, value_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_78 = local_t2p_l131_8161343142_71
                                value_79 = value_78
                            value_80 = _roots.keep(value_79)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_81 = local_t2p_l130_57da4bd172_5
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                _stmt_stack[-1].append(value_83)
                _roots.operands[0].append(value_83)
                return value_83
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e(state, local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e, unit_a28d0c353178, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e = True
    with state._heap.frame(state, (local_t2p_l277_0aa4415d08_0, local_t2p_l278_ed361bf816_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l278_ed361bf816_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("diff_3827")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l278_ed361bf816_1.get()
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
                value_11 = local_t2p_l278_ed361bf816_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l277_0aa4415d08_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_586b710a56(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_586b710a56, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_586b710a56), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5225403eae = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5225403eae(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, local_t2p_l312_ab6f8b126c_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5225403eae"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5225403eae, unit_28da8ff7f522, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5225403eae:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_e as unit_28da8ff7f522
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5225403eae = True
    with state._heap.frame(state, (local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, local_t2p_l312_ab6f8b126c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l311_53ad2dc0e0_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l312_ab6f8b126c_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l313_f74b5ddcdd_8 = value_8
                _roots.scopes[-1].append(local_t2p_l313_f74b5ddcdd_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l313_f74b5ddcdd_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l310_3975a271aa_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            def value_16(capture0):
                                def invoke(argument1):
                                    return unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_9cef241462(state, capture0, _Cell(argument1))
                                def clone():
                                    value_17 = capture0.get()
                                    value_18 = _Cell(value_17)
                                    return value_16(value_18)
                                return _Function(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_9cef241462, invoke, clone, state._function_code(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_as_9cef241462), (state, capture0,))
                            value_19 = _roots.keep(value_16(value_15))
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_13, value_20)
                            _stmt_stack[-1].append(value_21)
                            raise _Return(value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l314_1c638b37ab_21 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l313_f74b5ddcdd_8
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l314_1c638b37ab_21.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_24, value_26)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l313_f74b5ddcdd_8
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    raise _Return(value_30)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c081da7b6 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_7c081da7b6(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_7c081da7b6"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c081da7b6, unit_a28d0c353178, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c081da7b6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7c081da7b6 = True
    with state._heap.frame(state, (local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l443_7cdff1acde_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l442_981916214f_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_f536cf84dd(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_f536cf84dd, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_f536cf84dd), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_54e3a67fbe = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_54e3a67fbe(state, local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_54e3a67fbe"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_54e3a67fbe, unit_a28d0c353178, unit_de9cf03b56cf
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_54e3a67fbe:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_54e3a67fbe = True
    with state._heap.frame(state, (local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l480_3616a0eccc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("options_4544")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l480_3616a0eccc_1.get()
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
                value_11 = local_t2p_l480_3616a0eccc_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l479_05409d6a8c_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_16607d397c(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_16607d397c, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_16607d397c), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_8df1e7f2a4 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_8df1e7f2a4(state, local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1, local_t2p_l500_93817ce5d7_2, local_t2p_l501_1fb8749e80_3, local_t2p_l502_99e128b1e4_4):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_8df1e7f2a4"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_8df1e7f2a4, unit_4d89f1d7a209, unit_5050791fda55
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_8df1e7f2a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_8df1e7f2a4 = True
    with state._heap.frame(state, (local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1, local_t2p_l500_93817ce5d7_2, local_t2p_l501_1fb8749e80_3, local_t2p_l502_99e128b1e4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l498_469f77a78e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l502_99e128b1e4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l499_e1383f4d52_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l500_93817ce5d7_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l502_99e128b1e4_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l502_99e128b1e4_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_fn_36c0711138(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_d1d252f1e6 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_d1d252f1e6(state, local_t2p_l620_e3a4465859_0, local_t2p_l621_978a7447ec_1, local_t2p_l622_45ac3b43a3_2, local_t2p_l623_9ee99d117b_3, local_t2p_l624_a8286437f2_4, local_t2p_l625_0c37b66775_5):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_d1d252f1e6"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_d1d252f1e6, unit_de9cf03b56cf
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_d1d252f1e6:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_d1d252f1e6 = True
    with state._heap.frame(state, (local_t2p_l620_e3a4465859_0, local_t2p_l621_978a7447ec_1, local_t2p_l622_45ac3b43a3_2, local_t2p_l623_9ee99d117b_3, local_t2p_l624_a8286437f2_4, local_t2p_l625_0c37b66775_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l620_e3a4465859_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l621_978a7447ec_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l625_0c37b66775_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l622_45ac3b43a3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l623_9ee99d117b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_fn_bed1414de1(state, value_8, value_10, value_12, value_14, value_16)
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
