# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311, unit_f0ba9b9a908a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311:
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_4e950df311 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332, unit_73fb79184e9a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_9e02abe332 = True
    with state._heap.frame(state, (local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l133_93c8fd8dd5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l134_a802cd0be7_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_me_d47d646aa9(state, value_5, value_7)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2(state, local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2, unit_4510969f2f81, unit_5050791fda55, unit_51fda80c043a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2 = True
    with state._heap.frame(state, (local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l270_e75ef8568a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l270_e75ef8568a_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("context")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l271_bf8de92c10_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l271_bf8de92c10_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l271_bf8de92c10_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "waterfall"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l272_de3e04135b_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l272_de3e04135b_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l271_bf8de92c10_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l272_de3e04135b_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l273_599ca134c8_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l273_599ca134c8_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l273_599ca134c8_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l271_bf8de92c10_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l272_de3e04135b_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = "loader/patch-context"
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l270_e75ef8568a_1.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(0.0)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l270_e75ef8568a_1.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l270_e75ef8568a_1.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("diff_3827")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l269_2fffba3d24_0.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            def value_51(capture0, capture1, capture2):
                                def invoke(argument3, argument4):
                                    return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_52 = capture0.get()
                                    value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                                    value_54 = _Cell(value_53)
                                    value_55 = capture1.get()
                                    value_56 = _Cell(value_55)
                                    value_57 = capture2.get()
                                    value_58 = _Cell(value_57)
                                    return value_51(value_54, value_56, value_58)
                                return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_43cf6c66c8), (state, capture0, capture1, capture2,))
                            value_59 = _roots.keep(value_51(value_43, value_48, value_50))
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_38, value_39, value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_33, value_37, value_62], 3))
                            local_t2p_l274_814c01004e_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l274_814c01004e_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l270_e75ef8568a_1.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l269_2fffba3d24_0.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                def value_76(capture0):
                    def invoke(argument1):
                        return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2(state, capture0, _Cell(argument1))
                    def clone():
                        value_77 = capture0.get()
                        value_78 = _Cell(value_77)
                        return value_76(value_78)
                    return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_7c828fdfb2), (state, capture0,))
                value_79 = _roots.keep(value_76(value_75))
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_73, value_80)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8, unit_40369aa6799f, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8 = True
    with state._heap.frame(state, (local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l307_165bfd6498_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l307_165bfd6498_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("fiber")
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
                value_13 = local_t2p_l307_165bfd6498_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l306_e215249c92_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_dd835f0cdc), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632(state, local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632, unit_232313f05355, unit_40369aa6799f, unit_8bbb157562b1, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632 = True
    with state._heap.frame(state, (local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("vendor_loader_src_config_entry_ts:1261")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("sortKeys")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_9()
                    return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_ca_5c83bfb1fe), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_3, value_4, value_5, value_6, value_7, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l435_db9aa165d2_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("options")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _roots.keep(_Vector([value_22], 1))
                        local_t2p_l436_f9299e6a57_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l436_f9299e6a57_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("sortKeys")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l435_db9aa165d2_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l434_82ee72bd7a_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0):
                    def invoke(argument1):
                        return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a(state, capture0, _Cell(argument1))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        return value_35(value_37)
                    return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_e890aefd5a), (state, capture0,))
                value_38 = _roots.keep(value_35(value_34))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_39)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4(state, local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4, unit_7b3fe7ddb961, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4 = True
    with state._heap.frame(state, (local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l438_aa2616c465_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l439_3c123da189_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l439_3c123da189_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = "options"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l440_8d797c0d3a_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l440_8d797c0d3a_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l438_aa2616c465_1.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("options_4565")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l441_8510a59661_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l441_8510a59661_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l439_3c123da189_5
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l440_8d797c0d3a_8
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l441_8510a59661_13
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
                        value_23 = local_t2p_l441_8510a59661_13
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
                value_26 = local_t2p_l438_aa2616c465_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l437_889804e607_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0):
                    def invoke(argument1):
                        return fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632(state, capture0, _Cell(argument1))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        return value_30(value_32)
                    return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_be9b32d632), (state, capture0,))
                value_33 = _roots.keep(value_30(value_29))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_34)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308(state, local_t2p_l456_b9221b7e47_0, local_t2p_l457_5c93c63624_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4687b9c308 = True
    with state._heap.frame(state, (local_t2p_l456_b9221b7e47_0, local_t2p_l457_5c93c63624_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l457_5c93c63624_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("legacy_4640")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l457_5c93c63624_1.get()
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
                value_11 = local_t2p_l457_5c93c63624_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l456_b9221b7e47_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_c1b761b22d), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d(state, local_t2p_l465_674f3ec0aa_0, local_t2p_l466_b2a921a891_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d, unit_2ba5cc3acfc5, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c17cae461d = True
    with state._heap.frame(state, (local_t2p_l465_674f3ec0aa_0, local_t2p_l466_b2a921a891_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l466_b2a921a891_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = False
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l466_b2a921a891_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l465_674f3ec0aa_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a(state, local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a = True
    with state._heap.frame(state, (local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l474_1c07885d0b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = False
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l474_1c07885d0b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l473_c953517ffb_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5(state, local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3604bd20f5 = True
    with state._heap.frame(state, (local_t2p_l475_7e914a0058_0, local_t2p_l476_ffeb3cef7b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l476_ffeb3cef7b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._equal_e18b50ad06c684(value_5, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l476_ffeb3cef7b_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l475_7e914a0058_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_adf14e336a), (state, capture0,))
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
                        value_18 = local_t2p_l476_ffeb3cef7b_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l475_7e914a0058_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_04d39048cd), (state, capture0,))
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1(state, local_t2p_l680_60d4bff0cf_0, local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1, unit_02e8c38ac988, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f0ba9b9a908a, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1 = True
    with state._heap.frame(state, (local_t2p_l680_60d4bff0cf_0, local_t2p_l681_68a5fc9c41_1, local_t2p_l682_ba80ab6d2f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l682_ba80ab6d2f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("ModuleNotFoundError")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("ModuleNotFoundError")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_5, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_17 = _Cell("location")
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(False)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                            _stmt_stack[-1].append(value_19)
                            local_t2p_l683_80b808841d_19 = _roots.bind(_Cell(value_19))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l683_80b808841d_19.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l681_68a5fc9c41_1.get()
                                    local_t2p_l684_6b13b4dad6_23 = value_23
                                    _roots.scopes[-1].append(local_t2p_l684_6b13b4dad6_23)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l684_6b13b4dad6_23
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = "getLocation"
                                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l685_bed57af6b0_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l685_bed57af6b0_30)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l684_6b13b4dad6_23
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l685_bed57af6b0_30
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l686_92366ffb5a_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l686_92366ffb5a_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_38 = local_t2p_l686_92366ffb5a_36
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l684_6b13b4dad6_23
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l685_bed57af6b0_30
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_44():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_45 = "name"
                                                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                                    value_47 = _Cell(value_46)
                                                    value_48 = _Vector([value_47], 1)
                                                    local_t2p_l687_bc56bf406b_48 = _roots.bind(_Cell(value_48))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_50 = _roots.keep(local_t2p_l687_bc56bf406b_48)
                                                value_51 = value_50
                                            return value_51
                                        value_52 = _roots.keep(value_44())
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _roots.keep(_Vector([value_55], 1))
                                        local_t2p_l688_493fa9e565_56 = _roots.bind(_Cell(value_56))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_58 = _roots.keep(local_t2p_l688_493fa9e565_56)
                                    value_59 = value_58
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = value_61
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_63)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_65 = local_t2p_l683_80b808841d_19.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                            if value_69:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_70 = _Cell("first")
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = _Cell(False)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_70, value_71)
                                        _stmt_stack[-1].append(value_72)
                                        local_t2p_l689_b1b645e8d3_72 = _roots.bind(_Cell(value_72))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_74 = _Cell("hints")
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = _Cell(False)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_74, value_75)
                                        _stmt_stack[-1].append(value_76)
                                        local_t2p_l690_e5fb00f723_76 = _roots.bind(_Cell(value_76))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_78():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_79 = local_t2p_l682_ba80ab6d2f_2.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell("message")
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    local_t2p_l691_23161ab220_82 = value_82
                                                    _roots.scopes[-1].append(local_t2p_l691_23161ab220_82)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_84 = local_t2p_l691_23161ab220_82
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = "split"
                                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = _Cell(value_87)
                                                    _stmt_stack[-1].append(value_88)
                                                    value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    local_t2p_l692_134db50d7d_89 = value_89
                                                    _roots.scopes[-1].append(local_t2p_l692_134db50d7d_89)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_91 = local_t2p_l691_23161ab220_82
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = local_t2p_l692_134db50d7d_89
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                                                    _stmt_stack[-1].append(value_95)
                                                    local_t2p_l693_291882e2f9_95 = value_95
                                                    _roots.scopes[-1].append(local_t2p_l693_291882e2f9_95)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_97 = local_t2p_l693_291882e2f9_95
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = local_t2p_l691_23161ab220_82
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = local_t2p_l692_134db50d7d_89
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_103 = "\n"
                                                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                                                        value_105 = _Cell(value_104)
                                                        value_106 = _Vector([value_105], 1)
                                                        local_t2p_l694_4663863b8a_106 = _roots.bind(_Cell(value_106))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_108 = _roots.keep(local_t2p_l694_4663863b8a_106)
                                                    value_109 = value_108
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = value_111
                                            return value_112
                                        value_113 = _roots.keep(value_78())
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_114)
                                        _stmt_stack[-1].append(value_115)
                                        local_t2p_l695_c036deef79_115 = _roots.bind(_Cell(value_115))
                                    with _roots.heap.statement_context:
                                        value_117 = local_t2p_l689_b1b645e8d3_72.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        def value_119():
                                            with _roots.heap.scope_context:
                                                try:
                                                    local_t2p_l696_cdc11a75b6_119 = _roots.bind(_Cell(None, False))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_121 = None
                                                    try:
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_123 = local_t2p_l695_c036deef79_115.get()
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell(value_123)
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_124, value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                local_t2p_l696_cdc11a75b6_119.value = value_126
                                                        except _Thrown as value_122:
                                                            if value_122.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l697_7c5a81d2ed_126 = _roots.bind(_Cell(value_122.value))
                                                                    with _roots.heap.statement_context:
                                                                        value_128 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_130 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_132():
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_133 = local_t2p_l695_c036deef79_115.get()
                                                                                                    _stmt_stack[-1].append(value_133)
                                                                                                    value_134 = _Cell(value_133)
                                                                                                    _stmt_stack[-1].append(value_134)
                                                                                                    value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_134)
                                                                                            value_132()
                                                                                        except _Thrown as value_131:
                                                                                            if value_131.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l698_842daee19c_135 = _roots.bind(_Cell(value_131.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_131:
                                                                                        value_130 = value_131
                                                                                    if not isinstance(value_130, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_130):
                                                                                                pass
                                                                                        except BaseException as value_131:
                                                                                            value_130 = value_131
                                                                                    if value_130 is not None:
                                                                                        raise value_130
                                                                            except _Thrown as value_129:
                                                                                if value_129.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l699_7be156771c_136 = _roots.bind(_Cell(value_129.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_129:
                                                                            value_128 = value_129
                                                                        if not isinstance(value_128, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_128):
                                                                                    pass
                                                                            except BaseException as value_129:
                                                                                value_128 = value_129
                                                                        if value_128 is not None:
                                                                            raise value_128
                                                                    with _roots.heap.statement_context:
                                                                        value_138 = local_t2p_l697_7c5a81d2ed_126.get()
                                                                        _stmt_stack[-1].append(value_138)
                                                                        raise _Thrown("_exception_e18b50ad06c684", value_138, True)
                                                            else:
                                                                raise
                                                    except BaseException as value_122:
                                                        value_121 = value_122
                                                    if not isinstance(value_121, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_121):
                                                                pass
                                                        except BaseException as value_122:
                                                            value_121 = value_122
                                                    if value_121 is not None:
                                                        raise value_121
                                                value_139 = local_t2p_l696_cdc11a75b6_119.get()
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = value_139
                                            return value_140
                                        value_141 = _roots.keep(value_119())
                                        value_142 = _Cell(value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_142)
                                    with _roots.heap.statement_context:
                                        value_144 = local_t2p_l690_e5fb00f723_76.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        def value_146():
                                            with _roots.heap.scope_context:
                                                try:
                                                    local_t2p_l700_7aaa304b72_146 = _roots.bind(_Cell(None, False))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_148 = None
                                                    try:
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_150 = local_t2p_l695_c036deef79_115.get()
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = _Cell(value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureRest_398758__01a26f86ec(state, value_151, value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                local_t2p_l700_7aaa304b72_146.value = value_153
                                                        except _Thrown as value_149:
                                                            if value_149.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l701_5f794eb7c4_153 = _roots.bind(_Cell(value_149.value))
                                                                    with _roots.heap.statement_context:
                                                                        value_155 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_157 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_159():
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_160 = local_t2p_l695_c036deef79_115.get()
                                                                                                    _stmt_stack[-1].append(value_160)
                                                                                                    value_161 = _Cell(value_160)
                                                                                                    _stmt_stack[-1].append(value_161)
                                                                                                    value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_161)
                                                                                            value_159()
                                                                                        except _Thrown as value_158:
                                                                                            if value_158.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l702_aeca9e656a_162 = _roots.bind(_Cell(value_158.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_158:
                                                                                        value_157 = value_158
                                                                                    if not isinstance(value_157, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_157):
                                                                                                pass
                                                                                        except BaseException as value_158:
                                                                                            value_157 = value_158
                                                                                    if value_157 is not None:
                                                                                        raise value_157
                                                                            except _Thrown as value_156:
                                                                                if value_156.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l703_80f3c30de0_163 = _roots.bind(_Cell(value_156.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_156:
                                                                            value_155 = value_156
                                                                        if not isinstance(value_155, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_155):
                                                                                    pass
                                                                            except BaseException as value_156:
                                                                                value_155 = value_156
                                                                        if value_155 is not None:
                                                                            raise value_155
                                                                    with _roots.heap.statement_context:
                                                                        value_165 = local_t2p_l701_5f794eb7c4_153.get()
                                                                        _stmt_stack[-1].append(value_165)
                                                                        raise _Thrown("_exception_e18b50ad06c684", value_165, True)
                                                            else:
                                                                raise
                                                    except BaseException as value_149:
                                                        value_148 = value_149
                                                    if not isinstance(value_148, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_148):
                                                                pass
                                                        except BaseException as value_149:
                                                            value_148 = value_149
                                                    if value_148 is not None:
                                                        raise value_148
                                                value_166 = local_t2p_l700_7aaa304b72_146.get()
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = value_166
                                            return value_167
                                        value_168 = _roots.keep(value_146())
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_145, value_169)
                                    _stmt_stack.append([])
                                    try:
                                        value_171 = local_t2p_l695_c036deef79_115.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_172, value_173)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_175 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _Cell("relocate")
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell("relocate")
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_176, value_177, value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        def value_183():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_184 = local_t2p_l682_ba80ab6d2f_2.get()
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = _Cell(value_184)
                                                    _stmt_stack[-1].append(value_185)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_186 = _Vector([], 0)
                                                                    local_t2p_l704_98633b8250_186 = _roots.bind(_Cell(value_186))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_188 = local_t2p_l704_98633b8250_186.get()
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = ""
                                                                    value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = _Cell(value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = local_t2p_l689_b1b645e8d3_72.get()
                                                                    _stmt_stack[-1].append(value_192)
                                                                    value_193 = _Cell(value_192)
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = _Cell(value_194)
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_195)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = _Cell(value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                                    value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_191, value_197)
                                                                    _stmt_stack[-1].append(value_198)
                                                                    value_199 = _Cell(value_198)
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = " (at name, "
                                                                    value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                                                    _stmt_stack[-1].append(value_201)
                                                                    value_202 = _Cell(value_201)
                                                                    _stmt_stack[-1].append(value_202)
                                                                    value_203 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7.get()
                                                                    _stmt_stack[-1].append(value_203)
                                                                    value_204 = _Cell(value_203)
                                                                    _stmt_stack[-1].append(value_204)
                                                                    value_205 = _Cell("formatLocation")
                                                                    _stmt_stack[-1].append(value_205)
                                                                    value_206 = _Cell("formatLocation")
                                                                    _stmt_stack[-1].append(value_206)
                                                                    value_207 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_204, value_205, value_206)
                                                                    _stmt_stack[-1].append(value_207)
                                                                    value_208 = _Cell(value_207)
                                                                    _stmt_stack[-1].append(value_208)
                                                                    value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_209)
                                                                    value_210 = _Cell(value_209)
                                                                    _stmt_stack[-1].append(value_210)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_211 = local_t2p_l683_80b808841d_19.get()
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = _Cell(value_211)
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212)
                                                                            _stmt_stack[-1].append(value_213)
                                                                            value_214 = _Cell(value_213)
                                                                            _stmt_stack[-1].append(value_214)
                                                                            value_215 = _roots.keep(_Vector([value_214], 1))
                                                                            local_t2p_l705_e7f5534963_215 = _roots.bind(_Cell(value_215))
                                                                        value_217 = _roots.keep(local_t2p_l705_e7f5534963_215)
                                                                        value_218 = value_217
                                                                    value_219 = _Cell(value_218)
                                                                    _stmt_stack[-1].append(value_219)
                                                                    value_220 = _Cell("formatLocation")
                                                                    _stmt_stack[-1].append(value_220)
                                                                    value_221 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_221)
                                                                    value_222 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_208, value_210, value_219, value_220, value_221)
                                                                    _stmt_stack[-1].append(value_222)
                                                                    value_223 = _Cell(value_222)
                                                                    _stmt_stack[-1].append(value_223)
                                                                    value_224 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_223)
                                                                    _stmt_stack[-1].append(value_224)
                                                                    value_225 = _Cell(value_224)
                                                                    _stmt_stack[-1].append(value_225)
                                                                    value_226 = ")"
                                                                    value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                                                                    _stmt_stack[-1].append(value_227)
                                                                    value_228 = _Cell(value_227)
                                                                    _stmt_stack[-1].append(value_228)
                                                                    value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_225, value_228)
                                                                    _stmt_stack[-1].append(value_229)
                                                                    value_230 = _Cell(value_229)
                                                                    _stmt_stack[-1].append(value_230)
                                                                    value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_202, value_230)
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = _Cell(value_231)
                                                                    _stmt_stack[-1].append(value_232)
                                                                    value_233 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_199, value_232)
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = value_188.capacity
                                                                    try:
                                                                        value_188.cells.append(_Cell(value_233))
                                                                        value_235 = len(value_188.cells)
                                                                        value_188.capacity = value_234 if value_235 <= value_234 else max(value_235, max(1, value_234 * 2))
                                                                        if value_188.capacity != value_234:
                                                                            value_188.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                                with _roots.heap.statement_context:
                                                                    value_236 = _roots.keep(local_t2p_l704_98633b8250_186)
                                                                    value_237 = _Cell(value_236)
                                                                    _stmt_stack[-1].append(value_237)
                                                                    value_238 = local_t2p_l690_e5fb00f723_76.get()
                                                                    _stmt_stack[-1].append(value_238)
                                                                    value_239 = _Cell(value_238)
                                                                    _stmt_stack[-1].append(value_239)
                                                                    value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                                                                    _stmt_stack[-1].append(value_240)
                                                                    value_241 = _Cell(value_240)
                                                                    _stmt_stack[-1].append(value_241)
                                                                    value_242 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_237, value_241)
                                                                value_243 = _roots.keep(local_t2p_l704_98633b8250_186)
                                                                value_244 = value_243
                                                            value_245 = _Cell(value_244)
                                                            _stmt_stack[-1].append(value_245)
                                                            value_246 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_245)
                                                            _stmt_stack[-1].append(value_246)
                                                            local_t2p_l706_09657225a7_246 = value_246
                                                            _roots.scopes[-1].append(local_t2p_l706_09657225a7_246)
                                                        with _roots.heap.statement_context:
                                                            value_248 = local_t2p_l706_09657225a7_246
                                                            value_249 = _Cell(value_248)
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = "join"
                                                            value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = _Cell(value_251)
                                                            _stmt_stack[-1].append(value_252)
                                                            value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_249, value_252)
                                                            _stmt_stack[-1].append(value_253)
                                                            local_t2p_l707_808941561b_253 = value_253
                                                            _roots.scopes[-1].append(local_t2p_l707_808941561b_253)
                                                        with _roots.heap.statement_context:
                                                            value_255 = local_t2p_l706_09657225a7_246
                                                            value_256 = _Cell(value_255)
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = local_t2p_l707_808941561b_253
                                                            value_258 = _Cell(value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_256, value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            local_t2p_l708_5e30f2c0b4_259 = value_259
                                                            _roots.scopes[-1].append(local_t2p_l708_5e30f2c0b4_259)
                                                        value_261 = local_t2p_l708_5e30f2c0b4_259
                                                        value_262 = _Cell(value_261)
                                                        _stmt_stack[-1].append(value_262)
                                                        value_263 = local_t2p_l706_09657225a7_246
                                                        value_264 = _Cell(value_263)
                                                        _stmt_stack[-1].append(value_264)
                                                        value_265 = local_t2p_l707_808941561b_253
                                                        value_266 = _Cell(value_265)
                                                        _stmt_stack[-1].append(value_266)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_267 = "\n"
                                                                value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                                                                value_269 = _Cell(value_268)
                                                                value_270 = _Vector([value_269], 1)
                                                                local_t2p_l709_b1faa52625_270 = _roots.bind(_Cell(value_270))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_272 = _roots.keep(local_t2p_l709_b1faa52625_270)
                                                            value_273 = value_272
                                                        value_274 = _Cell(value_273)
                                                        _stmt_stack[-1].append(value_274)
                                                        value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_262, value_264, value_266, value_274)
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = value_275
                                                    value_277 = _Cell(value_276)
                                                    _stmt_stack[-1].append(value_277)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_278 = local_t2p_l681_68a5fc9c41_1.get()
                                                            local_t2p_l710_4392852b6a_278 = value_278
                                                            _roots.scopes[-1].append(local_t2p_l710_4392852b6a_278)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_280 = local_t2p_l710_4392852b6a_278
                                                            value_281 = _Cell(value_280)
                                                            _stmt_stack[-1].append(value_281)
                                                            value_282 = "getOuterStack"
                                                            value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = _Cell(value_283)
                                                            _stmt_stack[-1].append(value_284)
                                                            value_285 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_281, value_284)
                                                            _stmt_stack[-1].append(value_285)
                                                            local_t2p_l711_e6ca9a797e_285 = value_285
                                                            _roots.scopes[-1].append(local_t2p_l711_e6ca9a797e_285)
                                                        with _roots.heap.statement_context:
                                                            value_287 = local_t2p_l710_4392852b6a_278
                                                            value_288 = _Cell(value_287)
                                                            _stmt_stack[-1].append(value_288)
                                                            value_289 = local_t2p_l711_e6ca9a797e_285
                                                            value_290 = _Cell(value_289)
                                                            _stmt_stack[-1].append(value_290)
                                                            value_291 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_288, value_290)
                                                            _stmt_stack[-1].append(value_291)
                                                            local_t2p_l712_bf83713cf2_291 = value_291
                                                            _roots.scopes[-1].append(local_t2p_l712_bf83713cf2_291)
                                                        value_293 = local_t2p_l712_bf83713cf2_291
                                                        value_294 = _Cell(value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = local_t2p_l710_4392852b6a_278
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = local_t2p_l711_e6ca9a797e_285
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_299 = _Vector([], 0)
                                                                local_t2p_l713_5ca124dbfe_299 = _roots.bind(_Cell(value_299))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_301 = _roots.keep(local_t2p_l713_5ca124dbfe_299)
                                                            value_302 = value_301
                                                        value_303 = _Cell(value_302)
                                                        _stmt_stack[-1].append(value_303)
                                                        value_304 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_294, value_296, value_298, value_303)
                                                        _stmt_stack[-1].append(value_304)
                                                        value_305 = value_304
                                                    value_306 = _Cell(value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = _roots.keep(_Vector([value_185, value_277, value_306], 3))
                                                    local_t2p_l714_8cfc59fefb_307 = _roots.bind(_Cell(value_307))
                                                value_309 = _roots.keep(local_t2p_l714_8cfc59fefb_307)
                                                value_310 = value_309
                                            return value_310
                                        value_311 = _roots.keep(value_183())
                                        value_312 = _Cell(value_311)
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = _Cell("relocate")
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _Cell(True)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_180, value_182, value_312, value_313, value_314)
                                        _stmt_stack[-1].append(value_315)
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_316 = local_t2p_l681_68a5fc9c41_1.get()
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell("ctx")
                        _stmt_stack[-1].append(value_318)
                        value_319 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_317, value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell("logger")
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_320, value_321)
                        _stmt_stack[-1].append(value_322)
                        local_t2p_l715_cfe8407563_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l715_cfe8407563_322)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_324 = local_t2p_l715_cfe8407563_322
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = "error"
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_325, value_328)
                        _stmt_stack[-1].append(value_329)
                        local_t2p_l716_627dc18c6e_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l716_627dc18c6e_329)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_331 = local_t2p_l715_cfe8407563_322
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l716_627dc18c6e_329
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_332, value_334)
                        _stmt_stack[-1].append(value_335)
                        local_t2p_l717_52e2ccf3b4_335 = value_335
                        _roots.scopes[-1].append(local_t2p_l717_52e2ccf3b4_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_337 = local_t2p_l717_52e2ccf3b4_335
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l715_cfe8407563_322
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = local_t2p_l716_627dc18c6e_329
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    with _roots.heap.scope_context:
                        try:
                            value_343 = local_t2p_l682_ba80ab6d2f_2.get()
                            value_344 = _Cell(value_343)
                            value_345 = _Vector([value_344], 1)
                            local_t2p_l718_7619bdef54_345 = _roots.bind(_Cell(value_345))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_347 = _roots.keep(local_t2p_l718_7619bdef54_345)
                        value_348 = value_347
                    value_349 = _Cell(value_348)
                    _stmt_stack[-1].append(value_349)
                    value_350 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_338, value_340, value_342, value_349)
                    _stmt_stack[-1].append(value_350)
                    value_351 = value_350
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_352)
                raise _Return(value_352)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc(state, local_t2p_l747_6887dac200_0, local_t2p_l748_c69dc87999_1, local_t2p_l749_43b5bcfde9_2, local_t2p_l750_a99328a5cb_3, local_t2p_l751_0ff01b33b6_4, local_t2p_l752_f592c34038_5):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_99169e8afc = True
    with state._heap.frame(state, (local_t2p_l747_6887dac200_0, local_t2p_l748_c69dc87999_1, local_t2p_l749_43b5bcfde9_2, local_t2p_l750_a99328a5cb_3, local_t2p_l751_0ff01b33b6_4, local_t2p_l752_f592c34038_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l747_6887dac200_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l748_c69dc87999_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l752_f592c34038_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l749_43b5bcfde9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l750_a99328a5cb_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_fn_1e0cbeb649(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322(state, local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2fc1d18322 = True
    with state._heap.frame(state, (local_t2p_l772_01e028b4d2_0, local_t2p_l773_25a2d54c13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l773_25a2d54c13_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l774_f1bfee5ad1_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l774_f1bfee5ad1_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = "_initTask"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l775_706758f197_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l775_706758f197_8)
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
                            local_t2p_l776_8a3d472d54_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l776_8a3d472d54_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l774_f1bfee5ad1_5
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l775_706758f197_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l776_8a3d472d54_12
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
                        value_22 = local_t2p_l776_8a3d472d54_12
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
                value_25 = local_t2p_l773_25a2d54c13_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l772_01e028b4d2_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11), (state, capture0,))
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
